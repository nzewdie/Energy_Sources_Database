""" Build a database of energy sources in the US. """


from argparse import ArgumentParser
import sqlite3
import sys


class EnergyDB:
    

    def __init__(self,filename):

        """ Sets the attributes and creates an instance 

        Args:
        filename (path): path to file

        Returns:
            None
        """
        self.filename = filename

        self.conn = sqlite3.connect(':memory:')
        self.read(self.filename)
    
    
    
    def read(self,filename):
        cursor = self.conn.cursor()
        """ reads in file and adds file into table 

        Args:
        filename (path): path to file

        Returns:
            None
        """
        res = cursor.execute("SELECT name FROM sqlite_master")
        if res.fetchone() is None:
            cursor.execute("CREATE TABLE production(year integer, state text, source text, mwh real)")

        
        f = open(filename,'r')
        f.readline()

        nfile = []

        for line in f:
            for s in line :

                s =line.split(',')
                year= int(s[0])
                megg = float(s[3])

                nline = (year,s[1],s[2],megg)

                nfile.append(nline)
        
        proval = f'''INSERT INTO production VALUES (?,?,?,?)'''

        cursor.executemany(proval,nfile)

        
        self.conn.commit()
    
    def production_by_source(self,source,year):
        """ gathers the number of producions that match the source and year param

        Args:
        source (string): the source of the produciton
        year (int): the year of the producion

        Returns:
            (int) the number of prodctions that match the source and year
        """        
        cursor = self.conn.cursor()
        lis = [source,year]

        know = cursor.execute('''SELECT mwh FROM production WHERE source=? AND year=?''',lis)

        
        total = know.fetchall()

        return len(total)

    def __del__(self):
        """ Clean up the database connection. """
        try:
            self.conn.close()
        except:
            pass







def main(filename):
    """ Build a database of energy sources and calculate the total production
    of solar and wind energy.
    
    Args:
        filename (str): path to a CSV file containing four columns:
            Year, State, Energy Source, Megawatthours.
    
    Side effects:
        Writes to stdout.
    """
    e = EnergyDB(filename)
    sources = [("solar", "Solar Thermal and Photovoltaic"),
               ("wind", "Wind")]
    for source_lbl, source_str in sources:
       print(f"Total {source_lbl} production in 2017: ",
             e.production_by_source(source_str, 2017))


def parse_args(arglist):
    """ Parse command-line arguments. """
    parser = ArgumentParser()
    parser.add_argument("file", help="path to energy CSV file")
    return parser.parse_args(arglist)


if __name__ == "__main__":
    args = parse_args(sys.argv[1:])
    main(args.file)
