---
type: "Dataset"
title: "cementerios"
description: "Capa vectorial sit:cementerios de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_cementerios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_cementerios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_cementerios/metadata.json"
    title: "Metadatos de sit:cementerios en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_cementerios/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cementerios"
    alt_label:
      - "sit:cementerios"
      - "geodatosbolivia_lapaz_sit_sit_cementerios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_cementerios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5704
      sha256: "68a543801b54545478a6096ab98ee31f224366023cfba9ae87ae35a8f74881e7"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_cementerios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8660
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_cementerios/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20770
      sha256: "300cbd1697038b9468c46e23eec4eb8d799b4178ec0db0003f8ef19c6df6b16d"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_cementerios/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_cementerios/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_cementerios/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.15132, -16.586749, -68.040387, -16.432024]
---

# cementerios

Capa vectorial sit:cementerios de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:cementerios`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_cementerios`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_cementerios)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 21
- **Extensión WGS84:** `[-68.15132, -16.586749, -68.040387, -16.432024]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_cementerios/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_cementerios) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_cementerios`).
[^metadata]: Metadatos de sit:cementerios en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_cementerios/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_cementerios/datapackage.json`).
