---
type: "Dataset"
title: "vias_sit"
description: "Capa vectorial DEGEM:vias_sit de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_vias_sit"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_vias_sit)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias_sit/metadata.json"
    title: "Metadatos de DEGEM:vias_sit en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias_sit/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vias_sit"
    alt_label:
      - "DEGEM:vias_sit"
      - "geodatosbolivia_lapaz_ssem_degem_vias_sit"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_vias_sit/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2798751
      sha256: "491b98f0d6613cf6e1b72a928fa37a0465accd440bd7368fa1ec2c1bcf10212d"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_vias_sit/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13216053
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_vias_sit/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1004397
      sha256: "107d0d04702ff6a96fab69590527cd2543bc2329ad64a82ef207d21b74d3681b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias_sit/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias_sit/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias_sit/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.242745, -16.608227, -67.727811, -15.862958]
---

# vias_sit

Capa vectorial DEGEM:vias_sit de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `DEGEM:vias_sit`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_degem_vias_sit`](https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_vias_sit)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:3857`
- **Número de entidades:** 25972
- **Extensión WGS84:** `[-68.242745, -16.608227, -67.727811, -15.862958]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias_sit/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_vias_sit) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_vias_sit`).
[^metadata]: Metadatos de DEGEM:vias_sit en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias_sit/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias_sit/datapackage.json`).
