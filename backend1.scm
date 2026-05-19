#lang racket

(require racket/tcp)
(require racket/string)


;; SET OPERATIONS FUNCTIONS

;; member?
(define (member? x set)
  (cond
    ((null? set) #f)
    ((equal? x (car set)) #t)
    (else (member? x (cdr set)))))

;; union :  A ∪ B 
(define (union A B)
  (cond
    ((null? A) B)
    ((member? (car A) B)
     (union (cdr A) B))
    (else
     (cons (car A) (union (cdr A) B)))))

;; intersection : A ∩ B 
(define (intersection A B)
  (cond
    ((null? A) '())
    ((member? (car A) B)
     (cons (car A) (intersection (cdr A) B)))
    (else
     (intersection (cdr A) B))))

;; difference A - B 
(define (difference A B)
  (cond
    ((null? A) '())
    ((member? (car A) B)
     (difference (cdr A) B))
    (else
     (cons (car A) (difference (cdr A) B)))))

;; complement : A' 
(define (complement A universal)
  (difference universal A))

;; subset? checks if A is subset of B
(define (subset? A B)
  (cond
    ((null? A) #t)
    ((member? (car A) B)
     (subset? (cdr A) B))
    (else #f)))

;; cardinality : length of the set
(define (cardinality A)
  (length A))


;; ═══════════════════════════════════════════════════
;; PARSE AND FORMAT HELPERS
;; ═══════════════════════════════════════════════════

;; parseSet : convert string to list
;; "1,2,3" -> (1 2 3)
(define (parseSet str)
  (map string->number (string-split str ",")))

;; listToString : convert list to string
;; (1 2 3) -> "1,2,3"
(define (listToString lst)
  (if (null? lst)
      "empty"
      (string-join (map number->string lst) ",")))


;; ═══════════════════════════════════════════════════
;; REQUEST PROCESSOR
;; ═══════════════════════════════════════════════════

(define (processRequest input)
  (let ((parts (string-split input "|")))
    (let ((command (list-ref parts 0)))
      (cond

        ;; union|1,2,3|3,4,5
        ((string=? command "union")
         (let ((A (parseSet (list-ref parts 1)))
               (B (parseSet (list-ref parts 2))))
           (listToString (union A B))))

        ;; intersection|1,2,3|2,3,4
        ((string=? command "intersection")
         (let ((A (parseSet (list-ref parts 1)))
               (B (parseSet (list-ref parts 2))))
           (listToString (intersection A B))))

        ;; difference|1,2,3|2,3
        ((string=? command "difference")
         (let ((A (parseSet (list-ref parts 1)))
               (B (parseSet (list-ref parts 2))))
           (listToString (difference A B))))

        ;; complement|1,2|1,2,3,4,5
        ((string=? command "complement")
         (let ((A (parseSet (list-ref parts 1)))
               (U (parseSet (list-ref parts 2))))
           (listToString (complement A U))))

        ;; subset|1,2|1,2,3
        ((string=? command "subset")
         (let ((A (parseSet (list-ref parts 1)))
               (B (parseSet (list-ref parts 2))))
           (if (subset? A B) "Yes" "No")))

        ;; cardinality|1,2,3,4
        ((string=? command "cardinality")
         (let ((A (parseSet (list-ref parts 1))))
           (number->string (cardinality A))))
        ((string=? command "ping") "pong")
        
        (else "ERROR: unknown command")))))


;; ═══════════════════════════════════════════════════
;; TCP SERVER
;; ═══════════════════════════════════════════════════

(define (startServer)
  (let ((listener (tcp-listen 9999 5 #t)))
    (display "╔══════════════════════════════════╗")
    (newline)
    (display "║   Set Operations Server Ready    ║")
    (newline)
    (display "║   Listening on PORT 9999...      ║")
    (newline)
    (display "╚══════════════════════════════════╝")
    (newline)
    (serverLoop listener)))

(define (serverLoop listener)
  (let-values (((in out) (tcp-accept listener)))
    (let ((input (read-line in)))
      (display "Received: ")
      (display input)
      (newline)
      (let ((result (processRequest input)))
        (display result out)
        (newline out)
        (flush-output out)
        (display "Sent back: ")
        (display result)
        (newline)))
    (close-input-port in)
    (close-output-port out)
    (serverLoop listener)))

;; START SERVER
(startServer)