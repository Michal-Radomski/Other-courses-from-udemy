; Generate a 1000 Hz signal
(setf sound (hzosc 1000))

; Apply low-pass filtering
(setf filtered (lp sound 500))

; Play the result
(play filtered)
