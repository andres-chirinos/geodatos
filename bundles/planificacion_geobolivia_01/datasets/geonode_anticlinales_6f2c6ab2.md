---
type: "Dataset"
title: "Anticlinales de Bolivia (2000)"
description: "Información gepespacial de la identificación de la formación y localización de los anticlinales del territorio nacional, deformaciones en pliegue formadas en rocas dispuestas en estratos que resultan de esfuerzos tectónicos en gran parte de la Faja Subandina, Cordillera Oriental, Altiplano y la Cor…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_anticlinales_6f2c6ab2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_anticlinales_6f2c6ab2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_anticlinales_6f2c6ab2/metadata.json"
    title: "Metadatos de geonode:anticlinales_6f2c6ab2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_anticlinales_6f2c6ab2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Anticlinales de Bolivia (2000)"
    alt_label:
      - "geonode:anticlinales_6f2c6ab2"
      - "geodatosbolivia_planificacion_geobolivia_geonode_anticlinales_6f2c6ab2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_anticlinales_6f2c6ab2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 917064
      sha256: "f5bae65e0d2896d80b6bd9608e5e1ae549976de1746ae1b23d3085f0bedc2f9f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_anticlinales_6f2c6ab2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2133622
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_anticlinales_6f2c6ab2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 144392
      sha256: "e6fcb0419359609f74002ca0ab18db7ef8b17922ec104af6834b8892e5648e06"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_anticlinales_6f2c6ab2/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_anticlinales_6f2c6ab2/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_anticlinales_6f2c6ab2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.326506, -22.873046, -58.199047, -13.490151]
---

# Anticlinales de Bolivia (2000)

Información gepespacial de la identificación de la formación y localización de los anticlinales del territorio nacional, deformaciones en pliegue formadas en rocas dispuestas en estratos que resultan de esfuerzos tectónicos en gran parte de la Faja Subandina, Cordillera Oriental, Altiplano y la Cordillera occidental. Elaborado por el Servicio Nacional de Geología y Técnico de Minas (SERGEOTECMIN) en el año 2000 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:anticlinales_6f2c6ab2`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_anticlinales_6f2c6ab2`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_anticlinales_6f2c6ab2)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1195
- **Extensión WGS84:** `[-69.326506, -22.873046, -58.199047, -13.490151]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_anticlinales_6f2c6ab2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_anticlinales_6f2c6ab2) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_anticlinales_6f2c6ab2`).
[^metadata]: Metadatos de geonode:anticlinales_6f2c6ab2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_anticlinales_6f2c6ab2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_anticlinales_6f2c6ab2/datapackage.json`).
