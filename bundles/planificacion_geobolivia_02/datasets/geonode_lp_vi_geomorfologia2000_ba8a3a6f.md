---
type: "Dataset"
title: "Geomorfológico de los valles interandinos del departamento de La Paz (2000)"
description: "Información geoespacial del relieve de la superficie terrestre de los valles interandinos del departamento de La Paz, identificando formas o unidades geomorfológicas que combinan aspectos estructurales y erosivos de la región. Producido por el proyecto ZONISIG (Zonificacion Agroecologica y Socioeco…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_geomorfologia2000_ba8a3a6f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_geomorfologia2000_ba8a3a6f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_geomorfologia2000_ba8a3a6f/metadata.json"
    title: "Metadatos de geonode:lp_vi_geomorfologia2000_ba8a3a6f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_geomorfologia2000_ba8a3a6f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Geomorfológico de los valles interandinos del departamento de La Paz (2000)"
    alt_label:
      - "geonode:lp_vi_geomorfologia2000_ba8a3a6f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_geomorfologia2000_ba8a3a6f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_geomorfologia2000_ba8a3a6f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 299200
      sha256: "1c6015e1846efe472c2ce8315bb0c41e942e5e801e0f88e65a32da008210d776"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_geomorfologia2000_ba8a3a6f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 859008
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_geomorfologia2000_ba8a3a6f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 148623
      sha256: "63987212ffc95d0ad91c69fd5b5f290e90cde53b24629f887e7451973af31d72"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_geomorfologia2000_ba8a3a6f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_geomorfologia2000_ba8a3a6f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_geomorfologia2000_ba8a3a6f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.241634, -17.637599, -66.764097, -14.455035]
---

# Geomorfológico de los valles interandinos del departamento de La Paz (2000)

Información geoespacial del relieve de la superficie terrestre de los valles interandinos del departamento de La Paz, identificando formas o unidades geomorfológicas que combinan aspectos estructurales y erosivos de la región. Producido por el proyecto ZONISIG (Zonificacion Agroecologica y Socioeconomica de los Valles Interandinos de La Paz) y convenios de cooperación en el año 2000, a escala 1:25000.

## Ficha técnica

- **Capa original:** `geonode:lp_vi_geomorfologia2000_ba8a3a6f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_geomorfologia2000_ba8a3a6f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_geomorfologia2000_ba8a3a6f)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 68
- **Extensión WGS84:** `[-69.241634, -17.637599, -66.764097, -14.455035]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_geomorfologia2000_ba8a3a6f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_geomorfologia2000_ba8a3a6f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_geomorfologia2000_ba8a3a6f`).
[^metadata]: Metadatos de geonode:lp_vi_geomorfologia2000_ba8a3a6f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_geomorfologia2000_ba8a3a6f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_geomorfologia2000_ba8a3a6f/datapackage.json`).
