---
type: "Dataset"
title: "Mapa Puentes y Pasarelas Municipio del El Alto 2015"
description: "Muestra la ubicación y característica de los Puentes y Pasarelas del Municipio del El Alto, información obtenida del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.elalto_puentes_pasarelas"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.elalto_puentes_pasarelas)"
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
      es: "Mapa Puentes y Pasarelas Municipio del El Alto 2015"
    alt_label:
      - "GobMunicipal:elalto_puentes_pasarelas"
      - "geobolivia_GobMunicipal.elalto_puentes_pasarelas"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.elalto_puentes_pasarelas/GobMunicipal:elalto_puentes_pasarelas.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6877
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa Puentes y Pasarelas Municipio del El Alto 2015

Muestra la ubicación y característica de los Puentes y Pasarelas del Municipio del El Alto, información obtenida del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `GobMunicipal:elalto_puentes_pasarelas`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.elalto_puentes_pasarelas`](https://archive.org/details/geobolivia_GobMunicipal.elalto_puentes_pasarelas)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.elalto_puentes_pasarelas) (`https://archive.org/details/geobolivia_GobMunicipal.elalto_puentes_pasarelas`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
