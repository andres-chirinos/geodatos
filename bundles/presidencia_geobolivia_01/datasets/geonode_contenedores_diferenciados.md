---
type: "Dataset"
title: "Contenedores Diferenciados"
description: "La capa muestra la localización de los Contenedores Diferenciados, distribuidos en la ciudad de La Paz. Dato obtenido del geoportal IDE La Paz en fecha octubre del 2022."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_contenedores_diferenciados"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_contenedores_diferenciados)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_contenedores_diferenciados/metadata.json"
    title: "Metadatos de geonode:contenedores_diferenciados en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_contenedores_diferenciados/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Contenedores Diferenciados"
    alt_label:
      - "geonode:contenedores_diferenciados"
      - "geodatosbolivia_presidencia_geobolivia_geonode_contenedores_diferenciados"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_contenedores_diferenciados/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7437
      sha256: "e20f1f4ffb1a8384e2a6a24e3f3eb013d2b04a5edc1f1e3d69a340135b7806fb"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_contenedores_diferenciados/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20350
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_contenedores_diferenciados/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20193
      sha256: "dbf39bf8c1b6e82391bf55e63eda9bb61386d2e943e501e2463f274463cf311c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_contenedores_diferenciados/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_contenedores_diferenciados/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_contenedores_diferenciados/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.165061, -16.565656, -68.06001, -16.455792]
---

# Contenedores Diferenciados

La capa muestra la localización de los Contenedores Diferenciados, distribuidos en la ciudad de La Paz. Dato obtenido del geoportal IDE La Paz en fecha octubre del 2022.

## Ficha técnica

- **Capa original:** `geonode:contenedores_diferenciados`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_contenedores_diferenciados`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_contenedores_diferenciados)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 75
- **Extensión WGS84:** `[-68.165061, -16.565656, -68.06001, -16.455792]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_contenedores_diferenciados/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_contenedores_diferenciados) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_contenedores_diferenciados`).
[^metadata]: Metadatos de geonode:contenedores_diferenciados en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_contenedores_diferenciados/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_contenedores_diferenciados/datapackage.json`).
