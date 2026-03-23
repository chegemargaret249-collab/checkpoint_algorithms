#================
#PROBLEM 1
#================
Algorithm:sum_distinct
START
DECLARE set1[]=(3,1,7,9)
DECLARE set2[]=(2,4,1,9,3)
DECLARE sum1 =0
DECLARE sum2 =0
DECLARE found
FOR i=0 to length of set1-1 DO
    found=false
    FOR j=0 to length of set2_-1 DO
        IF set1[i] == set2[j] THEN
            found=TRUE
        BREAK
        ENDIF
    ENDFOR
    If found = FALSE THEN
        sum = sum + set1[i]
    ENDIF
ENDFOR
PRINT sum
END
================
PROBLEM 2
================
PROCEDURE dot_product(v1[],v2[],n,REF ps)
ps=0
FOR i=0 TO n-1 DO
ps=ps+(v1[i]*v2[size])
ENDFOR
END PROCEDURE
Algoritm:check orthogonality

START
INPUT n
FOR k=1 TO n DO
INPUT n
FOR k=1 TO n DO
INPUT size
DECLARE v1[size],v2[size]
FOR i=0 TO size-1 DO
INPUT v2[i]
ENDFOR
DECLARE ps
CALL dot_product(v1,v2,size,ps)
IF ps=0 THEN
PRINT "vectors are orthogonal"
ELSE 
PRINT "vectors are NOT orthogonal"
ENDIF
ENDFOR
END

FUNCTION dot_product(v1[],v2[],n)
DECLARE ps=0
FOR i=0 TO n_1 DO
ps=ps+(v1[i]*v2[i])
ENDFOR
RETURN ps
END FUNCTION
