---
type: "Dataset"
title: "Áreas de influencia establecimientos educativos"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areas_de_influencia_establecimientos_e_18b8448b7b6b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areas_de_influencia_establecimientos_e_18b8448b7b6b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_de_influencia_establecimientos_educativos_40c63570/metadata.json"
    title: "Metadatos de geonode:areas_de_influencia_establecimientos_educativos_40c63570 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_de_influencia_establecimientos_educativos_40c63570/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas de influencia establecimientos educativos"
    alt_label:
      - "geonode:areas_de_influencia_establecimientos_educativos_40c63570"
      - "geodatosbolivia_planificacion_geobolivia_geonode_areas_de_influencia_establecimientos_e_18b8448b7b6b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areas_de_influencia_establecimientos_e_18b8448b7b6b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22330912
      sha256: "a594e7bb9a0cc355fd73343370a600eeda05cf1d402b5d1059422bcce8be5f24"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areas_de_influencia_establecimientos_e_18b8448b7b6b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 84262664
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areas_de_influencia_establecimientos_e_18b8448b7b6b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2467822
      sha256: "9784853be368adb2aeeb004ff397884e76646cb9fecb77ccd37d955eb0bd3f65"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_de_influencia_establecimientos_educativos_40c63570/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_de_influencia_establecimientos_educativos_40c63570/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_de_influencia_establecimientos_educativos_40c63570/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.610507, -22.896882, -57.657781, -9.987698]
---

# Áreas de influencia establecimientos educativos

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:areas_de_influencia_establecimientos_educativos_40c63570`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_areas_de_influencia_establecimientos_e_18b8448b7b6b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areas_de_influencia_establecimientos_e_18b8448b7b6b)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17152
- **Extensión WGS84:** `[-69.610507, -22.896882, -57.657781, -9.987698]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_de_influencia_establecimientos_educativos_40c63570/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areas_de_influencia_establecimientos_e_18b8448b7b6b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areas_de_influencia_establecimientos_e_18b8448b7b6b`).
[^metadata]: Metadatos de geonode:areas_de_influencia_establecimientos_educativos_40c63570 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_de_influencia_establecimientos_educativos_40c63570/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_de_influencia_establecimientos_educativos_40c63570/datapackage.json`).
