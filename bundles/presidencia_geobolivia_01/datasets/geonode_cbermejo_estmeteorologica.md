---
type: "Dataset"
title: "Plan Director Cuenca Río Bermejo - Estaciones Meteorológicas_ Bolivia"
description: "El mapa muestra las 82 estaciones meteorológicas de la Cuenca del Río Bermejo que se halla en el departamento de Tarija, datos del Servicio Nacional de Meteorología e Hidrología (SENAMHI), una estación meteorológica es una instalación destinada a medir y registrar regularmente diversas variables me…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_estmeteorologica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_estmeteorologica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_estmeteorologica/metadata.json"
    title: "Metadatos de geonode:cbermejo_estmeteorologica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_estmeteorologica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Bermejo - Estaciones Meteorológicas_ Bolivia"
    alt_label:
      - "geonode:cbermejo_estmeteorologica"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_estmeteorologica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_estmeteorologica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7205
      sha256: "a26b6a0de57b7ef1ad9bacdcac0f02305904babd7d2e050d40be064bfd6bfc4e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_estmeteorologica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31329
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_estmeteorologica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25305
      sha256: "0be433d51155c26f80bc7f8fbc142f98af407c0679d9f314bbbb44369e842484"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_estmeteorologica/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_estmeteorologica/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_estmeteorologica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.98, -22.77, -63.87, -21.3]
---

# Plan Director Cuenca Río Bermejo - Estaciones Meteorológicas_ Bolivia

El mapa muestra las 82 estaciones meteorológicas de la Cuenca del Río Bermejo que se halla en el departamento de Tarija, datos del Servicio Nacional de Meteorología e Hidrología (SENAMHI), una estación meteorológica es una instalación destinada a medir y registrar regularmente diversas variables meteorológicas. Estos datos se utilizan tanto para la elaboración de predicciones meteorológicas a partir de modelos numéricos como para estudios climáticos. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016.

## Ficha técnica

- **Capa original:** `geonode:cbermejo_estmeteorologica`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_estmeteorologica`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_estmeteorologica)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 82
- **Extensión WGS84:** `[-64.98, -22.77, -63.87, -21.3]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_estmeteorologica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_estmeteorologica) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cbermejo_estmeteorologica`).
[^metadata]: Metadatos de geonode:cbermejo_estmeteorologica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_estmeteorologica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cbermejo_estmeteorologica/datapackage.json`).
