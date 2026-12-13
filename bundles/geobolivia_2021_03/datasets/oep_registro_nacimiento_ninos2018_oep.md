---
type: "Dataset"
title: "Inscripciones y Certificaciones Gratuitas de Niñas y Niños, Bolivia 2018"
description: "Muestra el total de inscripciones y certificaciones gratuitas de Niñas y Niños por departamento: Santa Cruz con 44.148, La Paz con 40.213, Cochabamba 29.294, Potosí 11.485, Tarija 8.242, Oruro 8.149, Beni 7.825, Chuquisaca 6.085, Pando 1.911, información obtenida de Órgano Electoral Plurinacional d…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/oep.Registro_Nacimiento_Ninos2018_Oep"
    title: "Ítem archivado en Archive.org (oep.Registro_Nacimiento_Ninos2018_Oep)"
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
      es: "Inscripciones y Certificaciones Gratuitas de Niñas y Niños, Bolivia 2018"
    alt_label:
      - "oep:Registro_Nacimiento_Ninos2018_Oep"
      - "oep.Registro_Nacimiento_Ninos2018_Oep"
  distributions:
    - ref: "https://archive.org/download/oep.Registro_Nacimiento_Ninos2018_Oep/oep:Registro_Nacimiento_Ninos2018_Oep.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4566393
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Inscripciones y Certificaciones Gratuitas de Niñas y Niños, Bolivia 2018

Muestra el total de inscripciones y certificaciones gratuitas de Niñas y Niños por departamento: Santa Cruz con 44.148, La Paz con 40.213, Cochabamba 29.294, Potosí 11.485, Tarija 8.242, Oruro 8.149, Beni 7.825, Chuquisaca 6.085, Pando 1.911, información obtenida de Órgano Electoral Plurinacional de Bolivia, hasta el 12 de noviembre del 2018

## Ficha técnica

- **Capa original:** `oep:Registro_Nacimiento_Ninos2018_Oep`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`oep.Registro_Nacimiento_Ninos2018_Oep`](https://archive.org/details/oep.Registro_Nacimiento_Ninos2018_Oep)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (oep.Registro_Nacimiento_Ninos2018_Oep) (`https://archive.org/details/oep.Registro_Nacimiento_Ninos2018_Oep`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
