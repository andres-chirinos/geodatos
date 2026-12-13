---
type: "Dataset"
title: "Infraestructura electrica del área metropolitana de La Paz_ 2011"
description: "Este mapa muestra la distribución geográfica de la infraestructura de generación y distribución de energía eléctrica en la ciudad de La Paz. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Institut…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_infraestructura_electrica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_infraestructura_electrica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_infraestructura_electrica/metadata.json"
    title: "Metadatos de geonode:infraestructura_electrica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_infraestructura_electrica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Infraestructura electrica del área metropolitana de La Paz_ 2011"
    alt_label:
      - "geonode:infraestructura_electrica"
      - "geodatosbolivia_presidencia_geobolivia_geonode_infraestructura_electrica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_infraestructura_electrica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14833
      sha256: "51fe706ac39e7b62428ad4bf111729cd1c7b078a096af8d2ea64c3ea77025724"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_infraestructura_electrica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28408
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_infraestructura_electrica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22083
      sha256: "ecd38f0894acdd3105dfebd687039d4ced7eca8ac49b4793a35cb22edff5ebde"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_infraestructura_electrica/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_infraestructura_electrica/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_infraestructura_electrica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.039467, -16.637351, -68.061801, -15.765834]
---

# Infraestructura electrica del área metropolitana de La Paz_ 2011

Este mapa muestra la distribución geográfica de la infraestructura de generación y distribución de energía eléctrica en la ciudad de La Paz. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:infraestructura_electrica`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_infraestructura_electrica`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_infraestructura_electrica)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24
- **Extensión WGS84:** `[-69.039467, -16.637351, -68.061801, -15.765834]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_infraestructura_electrica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_infraestructura_electrica) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_infraestructura_electrica`).
[^metadata]: Metadatos de geonode:infraestructura_electrica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_infraestructura_electrica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_infraestructura_electrica/datapackage.json`).
