---
type: "Dataset"
title: "Mapa de Riesgos del Municipio de La Paz"
description: "El mapa presenta información espacial de la localización y el grado riesgo en diferentes zonas en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_riesgoswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_riesgoswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgoswgs84/metadata.json"
    title: "Metadatos de geonode:riesgoswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgoswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Riesgos del Municipio de La Paz"
    alt_label:
      - "geonode:riesgoswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_riesgoswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_riesgoswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 843596
      sha256: "9e04ad08d30a9d8c57373c380ba0907c61cc2fd1574f0834d0363e0cd8f21dfd"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_riesgoswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3766963
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_riesgoswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 709609
      sha256: "090128ebd9fd48e8fc7c7a27aad292cec87bfa8c0df577090c968d654f7c0547"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgoswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgoswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgoswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171015, -16.602041, -68.025271, -16.436584]
---

# Mapa de Riesgos del Municipio de La Paz

El mapa presenta información espacial de la localización y el grado riesgo en diferentes zonas en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:riesgoswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_riesgoswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_riesgoswgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5321
- **Extensión WGS84:** `[-68.171015, -16.602041, -68.025271, -16.436584]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgoswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_riesgoswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_riesgoswgs84`).
[^metadata]: Metadatos de geonode:riesgoswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgoswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgoswgs84/datapackage.json`).
