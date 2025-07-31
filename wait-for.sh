#!/bin/sh
# wait-for.sh

host="$1"
shift
cmd="$@"

until nc -z "$host" 3306; do
  echo "Waiting for $host:3306..."
  sleep 1
done

echo "$host:3306 is available — executing command"
exec $cmd
