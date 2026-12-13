---
type: "Dataset"
title: "Área Natural de Gestión Integral del Agua Serranía de Santa Rosa - GAM Caraparí"
description: "Información geográfica del Área Natural de Gestión Integral del Agua Serranía de Santa Rosa, creada mediante Ley Municipal Nº 055 de fecha 18 de septiembre de 2019. Ubicada en la jurisdicción del municipio de Caraparí del departamento de Tarija."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmayaserraniasantarosa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmayaserraniasantarosa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayaserraniasantarosa/metadata.json"
    title: "Metadatos de geonode:mmayaserraniasantarosa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayaserraniasantarosa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Natural de Gestión Integral del Agua Serranía de Santa Rosa - GAM Caraparí"
    alt_label:
      - "geonode:mmayaserraniasantarosa"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmayaserraniasantarosa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmayaserraniasantarosa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7052
      sha256: "a71ef0c5703446a7d187317cc5eb7cb4fee00e276e6acdf56c8c3a62090b134b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmayaserraniasantarosa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3782
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmayaserraniasantarosa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18954
      sha256: "efb4ed1556ac7d8be1935d690e38aa20b603fd72aae85903d3efdd9e6046d847"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayaserraniasantarosa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayaserraniasantarosa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayaserraniasantarosa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.92119, -22.000157, -63.666765, -21.390264]
---

# Área Natural de Gestión Integral del Agua Serranía de Santa Rosa - GAM Caraparí

Información geográfica del Área Natural de Gestión Integral del Agua Serranía de Santa Rosa, creada mediante Ley Municipal Nº 055 de fecha 18 de septiembre de 2019. Ubicada en la jurisdicción del municipio de Caraparí del departamento de Tarija.

## Ficha técnica

- **Capa original:** `geonode:mmayaserraniasantarosa`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmayaserraniasantarosa`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmayaserraniasantarosa)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-63.92119, -22.000157, -63.666765, -21.390264]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayaserraniasantarosa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmayaserraniasantarosa) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmayaserraniasantarosa`).
[^metadata]: Metadatos de geonode:mmayaserraniasantarosa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayaserraniasantarosa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayaserraniasantarosa/datapackage.json`).
