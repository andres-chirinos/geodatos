---
type: "Dataset"
title: "Grado de aridez de Bolivia"
description: "Información geoespacial de las características de aridez del territorio boliviano, haciendo referencia a la falta de agua en el suelo y de humedad en el aire que establece una relación directa entre ambas, definiendo seis categorías de aridez. Publicado en el Atlas de riesgo agropecuario y cambio c…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ucr_grado_de_aridez_a7e84157"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ucr_grado_de_aridez_a7e84157)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_grado_de_aridez_a7e84157/metadata.json"
    title: "Metadatos de geonode:ucr_grado_de_aridez_a7e84157 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_grado_de_aridez_a7e84157/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Grado de aridez de Bolivia"
    alt_label:
      - "geonode:ucr_grado_de_aridez_a7e84157"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ucr_grado_de_aridez_a7e84157"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ucr_grado_de_aridez_a7e84157/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 418760
      sha256: "2ab19a965c8705363a6786ff36dd9d6bc6f1458f19bea0a77a649092dce8f3be"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ucr_grado_de_aridez_a7e84157/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1046201
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ucr_grado_de_aridez_a7e84157/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 135337
      sha256: "53a5584fd8966409a99dc649c1ef872925e4f76b0015699ccb946336cb022c0d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_grado_de_aridez_a7e84157/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_grado_de_aridez_a7e84157/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_grado_de_aridez_a7e84157/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.651537, -22.917969, -57.428363, -9.656503]
---

# Grado de aridez de Bolivia

Información geoespacial de las características de aridez del territorio boliviano, haciendo referencia a la falta de agua en el suelo y de humedad en el aire que establece una relación directa entre ambas, definiendo seis categorías de aridez. Publicado en el Atlas de riesgo agropecuario y cambio climático por la Unidad de Contingencia Rural a escala 1:5500000.

## Ficha técnica

- **Capa original:** `geonode:ucr_grado_de_aridez_a7e84157`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ucr_grado_de_aridez_a7e84157`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ucr_grado_de_aridez_a7e84157)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-69.651537, -22.917969, -57.428363, -9.656503]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_grado_de_aridez_a7e84157/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ucr_grado_de_aridez_a7e84157) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ucr_grado_de_aridez_a7e84157`).
[^metadata]: Metadatos de geonode:ucr_grado_de_aridez_a7e84157 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_grado_de_aridez_a7e84157/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_grado_de_aridez_a7e84157/datapackage.json`).
