---
type: "Dataset"
title: "camposdeportivoslt"
description: "Capa vectorial campos_deportivos:camposdeportivoslt de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_campos_deportivos_camposdeportivoslt"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_campos_deportivos_camposdeportivoslt)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/campos_deportivos_camposdeportivoslt/metadata.json"
    title: "Metadatos de campos_deportivos:camposdeportivoslt en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/campos_deportivos_camposdeportivoslt/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "camposdeportivoslt"
    alt_label:
      - "campos_deportivos:camposdeportivoslt"
      - "geodatosbolivia_lapaz_ssem_campos_deportivos_camposdeportivoslt"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_campos_deportivos_camposdeportivoslt/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 33325
      sha256: "7adaf180a19b392a5e2a65850c96fee0c114372261c8aa82228f692e22798f50"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_campos_deportivos_camposdeportivoslt/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 207934
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_campos_deportivos_camposdeportivoslt/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33796
      sha256: "d696656462dc76f9e82fc812583bf686003b314495b62b4e65fc7c7a52c03011"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/campos_deportivos_camposdeportivoslt/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/campos_deportivos_camposdeportivoslt/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/campos_deportivos_camposdeportivoslt/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.166216, -16.59078, -67.796084, -16.047195]
---

# camposdeportivoslt

Capa vectorial campos_deportivos:camposdeportivoslt de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `campos_deportivos:camposdeportivoslt`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_campos_deportivos_camposdeportivoslt`](https://archive.org/details/geodatosbolivia_lapaz_ssem_campos_deportivos_camposdeportivoslt)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 411
- **Extensión WGS84:** `[-68.166216, -16.59078, -67.796084, -16.047195]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/campos_deportivos_camposdeportivoslt/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_campos_deportivos_camposdeportivoslt) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_campos_deportivos_camposdeportivoslt`).
[^metadata]: Metadatos de campos_deportivos:camposdeportivoslt en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/campos_deportivos_camposdeportivoslt/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/campos_deportivos_camposdeportivoslt/datapackage.json`).
