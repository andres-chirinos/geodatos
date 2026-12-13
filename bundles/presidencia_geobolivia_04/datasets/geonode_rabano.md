---
type: "Dataset"
title: "Producción de Rábano en el Departamento de La Paz"
description: "Las áreas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento. Existe en la Amazonia potencial de producción de este cultivo. Otra zona con potencial se ubica en una faja de municipios distribuidos desde la zona de los Yungas del Norte (centro), Valles Cer…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rabano"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rabano)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rabano/metadata.json"
    title: "Metadatos de geonode:rabano en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rabano/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Rábano en el Departamento de La Paz"
    alt_label:
      - "geonode:rabano"
      - "geodatosbolivia_presidencia_geobolivia_geonode_rabano"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rabano/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 719807
      sha256: "49107b9e0701062e56df088c9f8d6b3fd681d6bf3f0d8543452061e3ead0dd86"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rabano/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1579438
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rabano/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 112613
      sha256: "db160c534197c93fdb45f4dfac6b501a104ff56b4b1009c5ac6e5000c2a8fd58"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rabano/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rabano/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rabano/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468839, -18.046856, -66.732113, -11.849681]
---

# Producción de Rábano en el Departamento de La Paz

Las áreas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento. Existe en la Amazonia potencial de producción de este cultivo. Otra zona con potencial se ubica en una faja de municipios distribuidos desde la zona de los Yungas del Norte (centro), Valles Cerrados (centro) y el Altiplano Central. El municipio de Mecapaca es el principal productor de rábano, tiene el 24% de la producción de este cultivo a nivel departamental.

## Ficha técnica

- **Capa original:** `geonode:rabano`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_rabano`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rabano)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 38
- **Extensión WGS84:** `[-69.468839, -18.046856, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rabano/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rabano) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rabano`).
[^metadata]: Metadatos de geonode:rabano en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rabano/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rabano/datapackage.json`).
