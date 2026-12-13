---
type: "Dataset"
title: "Producción de Lechuga en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento. El área con potencial de producción de este cultivo principalmente se ubica en la zona de los Valles Cerrados, ligeramente al sur, extendiéndose hacia el sur con municipios de la zona del alti…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lechuga"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lechuga)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lechuga/metadata.json"
    title: "Metadatos de geonode:lechuga en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lechuga/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Lechuga en el Departamento de La Paz"
    alt_label:
      - "geonode:lechuga"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lechuga"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lechuga/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1312410
      sha256: "cf558e58fb011d3418ef6376e44ec9c72af42f90d77bfc255164290a66a4f08a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lechuga/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3317507
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lechuga/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 204152
      sha256: "15c0c0ca0030f6355ac1b6b33b0d9042148688cbcad6609cb9aa1a259f49046f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lechuga/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lechuga/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lechuga/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468839, -18.046856, -66.732113, -11.849681]
---

# Producción de Lechuga en el Departamento de La Paz

Las zonas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento. El área con potencial de producción de este cultivo principalmente se ubica en la zona de los Valles Cerrados, ligeramente al sur, extendiéndose hacia el sur con municipios de la zona del altiplano Norte (sur-este) y un municipio del Altiplano Central ubicada al sur-este. Santiago de Callapa es el municipio con la mayor producción con el 30% del total.

## Ficha técnica

- **Capa original:** `geonode:lechuga`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lechuga`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lechuga)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 74
- **Extensión WGS84:** `[-69.468839, -18.046856, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lechuga/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lechuga) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lechuga`).
[^metadata]: Metadatos de geonode:lechuga en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lechuga/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lechuga/datapackage.json`).
