---
type: "Dataset"
title: "Mapa de clasificación climatica de Bolivia"
description: "El mapa determina las características climáticas de Bolivia, de acuerdo al Sistema de clasificación de la UNESCO en función del índice y grado de Aridez, disponibilidad de agua, periodo seco y el tipo de verano de cada región. El análisis se realizó con datos del Servicio Nacional de Meteorología e…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_climatica_unesco"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_climatica_unesco)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clasificacion_climatica_unesco/metadata.json"
    title: "Metadatos de geonode:clasificacion_climatica_unesco en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clasificacion_climatica_unesco/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de clasificación climatica de Bolivia"
    alt_label:
      - "geonode:clasificacion_climatica_unesco"
      - "geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_climatica_unesco"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_climatica_unesco/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 465016
      sha256: "eed6c062451cbba1c6cfd51227d30c57dc15eb8a7f9fe29513eacaf371823565"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_climatica_unesco/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1063594
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_climatica_unesco/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 132822
      sha256: "221469ce23d954ea2b13a89b89e9f191842dcc0d6963d80f1a5fea284ffaf747"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clasificacion_climatica_unesco/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clasificacion_climatica_unesco/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clasificacion_climatica_unesco/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.651537, -22.91797, -57.428363, -9.656503]
---

# Mapa de clasificación climatica de Bolivia

El mapa determina las características climáticas de Bolivia, de acuerdo al Sistema de clasificación de la UNESCO en función del índice y grado de Aridez, disponibilidad de agua, periodo seco y el tipo de verano de cada región. El análisis se realizó con datos del Servicio Nacional de Meteorología e Hidrología - SENAMHI y AASANA de la serie de datos 1971-2000. El mapa fué publicado en el Atlas de riesgo agropecuario y cambio climático por la Unidad de Contingencia Rural (UCR) a escala 1:5500000 en el año 2012.

## Ficha técnica

- **Capa original:** `geonode:clasificacion_climatica_unesco`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_climatica_unesco`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_climatica_unesco)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 77
- **Extensión WGS84:** `[-69.651537, -22.91797, -57.428363, -9.656503]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clasificacion_climatica_unesco/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_climatica_unesco) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_climatica_unesco`).
[^metadata]: Metadatos de geonode:clasificacion_climatica_unesco en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clasificacion_climatica_unesco/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clasificacion_climatica_unesco/datapackage.json`).
