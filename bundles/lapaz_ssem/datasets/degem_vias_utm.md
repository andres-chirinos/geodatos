---
type: "Dataset"
title: "vias_utm"
description: "Capa vectorial DEGEM:vias_utm de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_ssem"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_vias_utm"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_vias_utm)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias_utm/metadata.json"
    title: "Metadatos de DEGEM:vias_utm en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias_utm/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vias_utm"
    alt_label:
      - "DEGEM:vias_utm"
      - "geodatosbolivia_lapaz_ssem_degem_vias_utm"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_vias_utm/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2292313
      sha256: "a35d58b712167125e2f8d889601d3a0e6bf313df35a19cb01489843edd8142e8"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_vias_utm/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17738678
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_vias_utm/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 987238
      sha256: "8875b88285b2a15542a8939a65a55081490b674925f09dc76943ee236d9899cf"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_ssem.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias_utm/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias_utm/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias_utm/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171094, -16.6152, -68.008089, -16.402924]
---

# vias_utm

Capa vectorial DEGEM:vias_utm de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `DEGEM:vias_utm`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_degem_vias_utm`](https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_vias_utm)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 26003
- **Extensión WGS84:** `[-68.171094, -16.6152, -68.008089, -16.402924]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias_utm/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_vias_utm) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_vias_utm`).
[^metadata]: Metadatos de DEGEM:vias_utm en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias_utm/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias_utm/datapackage.json`).
