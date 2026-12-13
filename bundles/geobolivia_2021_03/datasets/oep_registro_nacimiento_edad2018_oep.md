---
type: "Dataset"
title: "Registro de Nacimiento por Tramos de Edad, Bolivia 2018"
description: "Muestra el total del registros por departamento, los tramos son: 0 a 1 año niños y niñas, de 1 a 12 años niños y niñas, de 12 a 18 años adolescentes, de 18 a 60 mayores y de 60 a más mayores. Santa Cruz con 44.717, La Paz con 40.926, Cochabamba 29.636, Potosí 11.623, Tarija 8.456, Oruro 8.226, Beni…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_oep.Registro_Nacimiento_Edad2018_Oep"
    title: "Ítem archivado en Archive.org (geobolivia_oep.Registro_Nacimiento_Edad2018_Oep)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv"
    title: "Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2021-04-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Registro de Nacimiento por Tramos de Edad, Bolivia 2018"
    alt_label:
      - "oep:Registro_Nacimiento_Edad2018_Oep"
      - "geobolivia_oep.Registro_Nacimiento_Edad2018_Oep"
  distributions:
    - ref: "https://archive.org/download/geobolivia_oep.Registro_Nacimiento_Edad2018_Oep/oep:Registro_Nacimiento_Edad2018_Oep.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4566960
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Registro de Nacimiento por Tramos de Edad, Bolivia 2018

Muestra el total del registros por departamento, los tramos son: 0 a 1 año niños y niñas, de 1 a 12 años niños y niñas, de 12 a 18 años adolescentes, de 18 a 60 mayores y de 60 a más mayores. Santa Cruz con 44.717, La Paz con 40.926, Cochabamba 29.636, Potosí 11.623, Tarija 8.456, Oruro 8.226, Beni 8.145, Chuquisaca 6.127, Pando 1.949, información obtenida del Órgano Electoral Plurinacional de Bolivia al 12 de noviembre de 2018

## Ficha técnica

- **Capa original:** `oep:Registro_Nacimiento_Edad2018_Oep`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_oep.Registro_Nacimiento_Edad2018_Oep`](https://archive.org/details/geobolivia_oep.Registro_Nacimiento_Edad2018_Oep)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_oep.Registro_Nacimiento_Edad2018_Oep) (`https://archive.org/details/geobolivia_oep.Registro_Nacimiento_Edad2018_Oep`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
