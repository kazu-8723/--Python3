#9-1
def good():
    return(["Harry", "Ron", "Hermione"])

print(good())

#9-2
def get_odds():
    for number in range(1, 10, 2):
        yield number
        #yield:関数を一時的に実行停止させることが出来る機能を持つ
        #メモリの消費量を抑えることが可能

count = 1
for number in get_odds():
    if count == 3:
        print("The third number is", number ,".")
        break
    count += 1

#9-3
#testという関数を定義。引数funcは「別の関数」を受け取る予定（デコレータ用の関数）。
def test(func):
    """
    testの中で new_func という別の関数（ラッパー）を定義。
    *args, **kwargs は任意の位置引数・キーワード引数を受け取る。
    これによりラップする関数と同じ引数を透過的に受け取れます。
    """
    def new_func(*args, **kwargs):
        print("start")
        """
        受け取った元の関数 func を実際に呼び出す。
        返り値があればそれを result に格納します。
        ここで func は greeting のことになります（後述のデコレータ適用で）。
        """
        result = func(*args, **kwargs)
        print("end")
        return result
    """
    test はラッパー関数 new_func を返します。これにより test は「関数を受け取って新しい関数を返す」デコレータの形になります。
    """
    return new_func

"""
これはデコレータ構文のショートカットです。
次に定義する greeting を test でラップします。
内部的には greeting = test(greeting) と書いたのと同じです。
つまり、元の greeting は new_func（ラッパー）に置き換わります。
"""
@test
def greeting():
    print("Hello")

greeting()

#9-4
"""
class OopsException(Exception):
    pass

raise OopsException()

try:
    raise OopsException
except OopsException:
    print("Caught an oops.")
"""
#9-5
for thing in (f"Got {number}" for number in range(10)):
    print(thing)
