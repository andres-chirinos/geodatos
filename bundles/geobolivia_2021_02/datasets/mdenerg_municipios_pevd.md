---
type: "Dataset"
title: "Municipios del Programa Electricidad para Vivir con Dignidad (PEVD), Bolivia 2018"
description: "Muestra los 88 municipios donde se aplica el Programa Electricidad para Vivir con Dignidad (PVED), que tiene como objetivo contribuir al incremento de la cobertura del servicio eléctrico. Dato obtenido del PVED."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdenerg.Municipios_PEVD"
    title: "Ítem archivado en Archive.org (geobolivia_mdenerg.Municipios_PEVD)"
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
      es: "Municipios del Programa Electricidad para Vivir con Dignidad (PEVD), Bolivia 2018"
    alt_label:
      - "mdenerg:Municipios_PEVD"
      - "geobolivia_mdenerg.Municipios_PEVD"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdenerg.Municipios_PEVD/mdenerg:Municipios_PEVD.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6148282
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Municipios del Programa Electricidad para Vivir con Dignidad (PEVD), Bolivia 2018

Muestra los 88 municipios donde se aplica el Programa Electricidad para Vivir con Dignidad (PVED), que tiene como objetivo contribuir al incremento de la cobertura del servicio eléctrico. Dato obtenido del PVED.

## Ficha técnica

- **Capa original:** `mdenerg:Municipios_PEVD`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdenerg.Municipios_PEVD`](https://archive.org/details/geobolivia_mdenerg.Municipios_PEVD)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdenerg.Municipios_PEVD) (`https://archive.org/details/geobolivia_mdenerg.Municipios_PEVD`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
