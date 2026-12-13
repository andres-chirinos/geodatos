---
type: "Dataset"
title: "Producción de Oca en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se extienden por las zonas de los Yungas del Norte, los Valles Cerrados, el Altiplano Norte y Altiplano Central del Departamento. Las zonas de producción con potencial productivo de este cultivo se distribuyr en 3 áreas, en el área principal se ubica en el Al…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oca/metadata.json"
    title: "Metadatos de geonode:oca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Oca en el Departamento de La Paz"
    alt_label:
      - "geonode:oca"
      - "geodatosbolivia_presidencia_geobolivia_geonode_oca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1114282
      sha256: "ee9f9c78114c1bfa39a5bc456e820661b6ecbe5de2be57e28b609d94c05020a3"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2588664
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 220418
      sha256: "88f62d6eb11087049303de78a2560289cab2400626bc7a0837b9dbbe54b844d4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oca/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oca/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468839, -18.046856, -66.732113, -13.950867]
---

# Producción de Oca en el Departamento de La Paz

Las zonas de producción de este cultivo se extienden por las zonas de los Yungas del Norte, los Valles Cerrados, el Altiplano Norte y Altiplano Central del Departamento.  Las zonas de producción con potencial productivo de este cultivo se distribuyr en 3 áreas, en el área principal se ubica en el Altiplano norte, una segunda área se ubica hacia el noroestede la zona de los Valles Cerrados y la tercera ubicada al sur-este de las conas de los Valles Cerrados y el Altiplano Centrel. Una mayoría de los municipios (65 de los 87 municipios) produce este cultivo, siendo el principal productor el municipio de Achacachi con el 11% a nivel departamental.

## Ficha técnica

- **Capa original:** `geonode:oca`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_oca`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oca)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 65
- **Extensión WGS84:** `[-69.468839, -18.046856, -66.732113, -13.950867]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oca) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oca`).
[^metadata]: Metadatos de geonode:oca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oca/datapackage.json`).
