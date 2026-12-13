---
type: "Dataset"
title: "Mapa de Mingitorios Municipio El Alto 2015"
description: "Muestra la ubicación y características de los Mingitorios del Municipio de El Alto, a escala 1:1000, obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.elalto_mingitorios"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.elalto_mingitorios)"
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
      es: "Mapa de Mingitorios Municipio El Alto 2015"
    alt_label:
      - "GobMunicipal:elalto_mingitorios"
      - "geobolivia_GobMunicipal.elalto_mingitorios"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.elalto_mingitorios/GobMunicipal:elalto_mingitorios.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 40548
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Mingitorios Municipio El Alto 2015

Muestra la ubicación y características de los Mingitorios del Municipio de El Alto,  a escala 1:1000, obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `GobMunicipal:elalto_mingitorios`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.elalto_mingitorios`](https://archive.org/details/geobolivia_GobMunicipal.elalto_mingitorios)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.elalto_mingitorios) (`https://archive.org/details/geobolivia_GobMunicipal.elalto_mingitorios`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
