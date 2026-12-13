---
type: "Dataset"
title: "Polígono de estudio de Municipio de La Paz, 2013"
description: "Muestra información sobre el polígono o área de estudio del Municipio de La Paz sobre el que se elaboró el Atlas Cartográfico del Municipio de La Paz. Gobierno Autónomo Municipal de La Paz, en el año 2013."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.poligono_estudiowgs84"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.poligono_estudiowgs84)"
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
      es: "Polígono de estudio de Municipio de La Paz, 2013"
    alt_label:
      - "GobMunicipal:poligono_estudiowgs84"
      - "geobolivia_GobMunicipal.poligono_estudiowgs84"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.poligono_estudiowgs84/GobMunicipal:poligono_estudiowgs84.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 53653
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Polígono de estudio de Municipio de La Paz, 2013

Muestra información sobre el polígono o área de estudio del Municipio de La Paz sobre el que se elaboró el Atlas Cartográfico del Municipio de La Paz. Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `GobMunicipal:poligono_estudiowgs84`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.poligono_estudiowgs84`](https://archive.org/details/geobolivia_GobMunicipal.poligono_estudiowgs84)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.poligono_estudiowgs84) (`https://archive.org/details/geobolivia_GobMunicipal.poligono_estudiowgs84`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
