#!/bin/sh
exec socat -T 60 TCP-LISTEN:5000,reuseaddr,fork EXEC:/home/ctf/bokobokobokobokobo,stderr
