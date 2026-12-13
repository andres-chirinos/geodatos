---
type: "Dataset"
title: "Mapa Cementerios del Municipio El Alto 2015"
description: "Muestra la ubicación y características de los Cementerios del Municipio de El Alto, a escala 1:1000. Obtenida a través de relevamiento de campo. Fuente Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.elalto_cementerio"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.elalto_cementerio)"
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
      es: "Mapa Cementerios del Municipio El Alto 2015"
    alt_label:
      - "GobMunicipal:elalto_cementerio"
      - "geobolivia_GobMunicipal.elalto_cementerio"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.elalto_cementerio/GobMunicipal:elalto_cementerio.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5767
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa Cementerios del Municipio El Alto 2015

Muestra la ubicación y características de los Cementerios del Municipio de El Alto, a escala 1:1000. Obtenida a través de relevamiento de campo. Fuente Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `GobMunicipal:elalto_cementerio`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.elalto_cementerio`](https://archive.org/details/geobolivia_GobMunicipal.elalto_cementerio)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.elalto_cementerio) (`https://archive.org/details/geobolivia_GobMunicipal.elalto_cementerio`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
