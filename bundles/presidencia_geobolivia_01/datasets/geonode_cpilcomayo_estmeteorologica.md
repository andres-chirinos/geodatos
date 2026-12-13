---
type: "Dataset"
title: "Plan Director Cuenca Río Pilcomayo - Estaciones Meteorológicas_ Bolivia"
description: "El mapa muestra las 188 estaciones meteorológicas de la Cuenca del Río Pilcomayo que se halla en el departamentos: Oruro, Potosí, Chuquisaca y Tarija, datos del Servicio Nacional de Meteorología e Hidrología (SENAMHI), una estación meteorológica es una instalación destinada a medir y registrar regu…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_estmeteorologica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_estmeteorologica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_estmeteorologica/metadata.json"
    title: "Metadatos de geonode:cpilcomayo_estmeteorologica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_estmeteorologica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pilcomayo - Estaciones Meteorológicas_ Bolivia"
    alt_label:
      - "geonode:cpilcomayo_estmeteorologica"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_estmeteorologica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_estmeteorologica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11670
      sha256: "7c798ffdb7bc8e69be111111619969e2e888a8fa25f77f321d9816af1fd93d2f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_estmeteorologica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 73181
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_estmeteorologica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36344
      sha256: "6e11cf45a1a6192676dc5e86f18518c73693564a2f63f58eeb804f8dc28a5722"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_estmeteorologica/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_estmeteorologica/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_estmeteorologica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.68, -22.08, -62.54, -18.8]
---

# Plan Director Cuenca Río Pilcomayo - Estaciones Meteorológicas_ Bolivia

El mapa muestra las 188 estaciones meteorológicas de la Cuenca del Río Pilcomayo que se halla en el departamentos: Oruro, Potosí, Chuquisaca y Tarija, datos del Servicio Nacional de Meteorología e Hidrología (SENAMHI), una estación meteorológica es una instalación destinada a medir y registrar regularmente diversas variables meteorológicas. Estos datos se utilizan tanto para la elaboración de predicciones meteorológicas a partir de modelos numéricos como para estudios climáticos. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016.

## Ficha técnica

- **Capa original:** `geonode:cpilcomayo_estmeteorologica`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_estmeteorologica`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_estmeteorologica)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 188
- **Extensión WGS84:** `[-66.68, -22.08, -62.54, -18.8]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_estmeteorologica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_estmeteorologica) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_estmeteorologica`).
[^metadata]: Metadatos de geonode:cpilcomayo_estmeteorologica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_estmeteorologica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_estmeteorologica/datapackage.json`).
