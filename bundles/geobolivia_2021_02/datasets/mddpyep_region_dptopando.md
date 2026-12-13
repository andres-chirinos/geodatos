---
type: "Dataset"
title: "Regiones del Departamento de Pando, Bolivia 2019"
description: "muestra las 3 regiones que conforman el departamento de Pando, que son: Amazonia Madre de Dios, Amazonia Tahuamano y Amazonia Manuripi, información obtenida del Ministerio de Desarrollo Productivo y Economía Plural elaborado el año 2013."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mddpyep.Region_DptoPando"
    title: "Ítem archivado en Archive.org (geobolivia_mddpyep.Region_DptoPando)"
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
      es: "Regiones del Departamento de Pando, Bolivia 2019"
    alt_label:
      - "mddpyep:Region_DptoPando"
      - "geobolivia_mddpyep.Region_DptoPando"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mddpyep.Region_DptoPando/mddpyep:Region_DptoPando.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 868061
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Regiones del Departamento de Pando, Bolivia 2019

muestra las 3 regiones que conforman el departamento de Pando, que son: Amazonia Madre de Dios, Amazonia Tahuamano y Amazonia Manuripi, información obtenida del Ministerio de Desarrollo Productivo y Economía Plural elaborado el año 2013.

## Ficha técnica

- **Capa original:** `mddpyep:Region_DptoPando`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mddpyep.Region_DptoPando`](https://archive.org/details/geobolivia_mddpyep.Region_DptoPando)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mddpyep.Region_DptoPando) (`https://archive.org/details/geobolivia_mddpyep.Region_DptoPando`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
