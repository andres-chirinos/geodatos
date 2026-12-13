---
type: "Dataset"
title: "camposdeportivos"
description: "Capa vectorial campos_deportivos:camposdeportivos de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_campos_deportivos_camposdeportivos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_campos_deportivos_camposdeportivos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/campos_deportivos_camposdeportivos/metadata.json"
    title: "Metadatos de campos_deportivos:camposdeportivos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/campos_deportivos_camposdeportivos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "camposdeportivos"
    alt_label:
      - "campos_deportivos:camposdeportivos"
      - "geodatosbolivia_lapaz_ssem_campos_deportivos_camposdeportivos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_campos_deportivos_camposdeportivos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 33318
      sha256: "f9770db5c8259aeb81947ad2fe04c5167986ecd630bf2cef5e140fd376117243"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_campos_deportivos_camposdeportivos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 207254
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_campos_deportivos_camposdeportivos/dataset.pmtiles"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/campos_deportivos_camposdeportivos/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/campos_deportivos_camposdeportivos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/campos_deportivos_camposdeportivos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.166216, -16.59078, -67.796084, -16.047195]
---

# camposdeportivos

Capa vectorial campos_deportivos:camposdeportivos de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `campos_deportivos:camposdeportivos`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_campos_deportivos_camposdeportivos`](https://archive.org/details/geodatosbolivia_lapaz_ssem_campos_deportivos_camposdeportivos)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 411
- **Extensión WGS84:** `[-68.166216, -16.59078, -67.796084, -16.047195]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/campos_deportivos_camposdeportivos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_campos_deportivos_camposdeportivos) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_campos_deportivos_camposdeportivos`).
[^metadata]: Metadatos de campos_deportivos:camposdeportivos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/campos_deportivos_camposdeportivos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/campos_deportivos_camposdeportivos/datapackage.json`).
