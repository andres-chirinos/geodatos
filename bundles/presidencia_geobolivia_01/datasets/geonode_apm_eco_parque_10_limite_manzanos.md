---
type: "Dataset"
title: "Límite de Manzanos - GAM Tupiza"
description: "Información geográfica de los límites de manzanos del área urbana del municipio de Tupiza del departamento de Potosí"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_apm_eco_parque_10_limite_manzanos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_apm_eco_parque_10_limite_manzanos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_apm_eco_parque_10_limite_manzanos/metadata.json"
    title: "Metadatos de geonode:apm_eco_parque__10_limite_manzanos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_apm_eco_parque_10_limite_manzanos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Límite de Manzanos - GAM Tupiza"
    alt_label:
      - "geonode:apm_eco_parque__10_limite_manzanos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_apm_eco_parque_10_limite_manzanos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_apm_eco_parque_10_limite_manzanos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 243492
      sha256: "4ab30a5f87d42d7f01bd6daebd7a6c0682e5d5a5e336b969998ada32bf274f42"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_apm_eco_parque_10_limite_manzanos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1467055
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_apm_eco_parque_10_limite_manzanos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 73563
      sha256: "d2179418c63a63b0ec5070ec6963674f4422a613a1e41983e487a20f8f6fc540"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_apm_eco_parque_10_limite_manzanos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_apm_eco_parque_10_limite_manzanos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_apm_eco_parque_10_limite_manzanos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.736377, -21.464344, -65.706215, -21.405783]
---

# Límite de Manzanos - GAM Tupiza

Información geográfica de los límites de manzanos del área urbana del municipio de Tupiza del departamento de Potosí

## Ficha técnica

- **Capa original:** `geonode:apm_eco_parque__10_limite_manzanos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_apm_eco_parque_10_limite_manzanos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_apm_eco_parque_10_limite_manzanos)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 657
- **Extensión WGS84:** `[-65.736377, -21.464344, -65.706215, -21.405783]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_apm_eco_parque_10_limite_manzanos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_apm_eco_parque_10_limite_manzanos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_apm_eco_parque_10_limite_manzanos`).
[^metadata]: Metadatos de geonode:apm_eco_parque__10_limite_manzanos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_apm_eco_parque_10_limite_manzanos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_apm_eco_parque_10_limite_manzanos/datapackage.json`).
