---
type: "Dataset"
title: "zonas_seguras"
description: "Capa vectorial DEGEM:zonas_seguras de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_zonas_seguras"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_zonas_seguras)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_seguras/metadata.json"
    title: "Metadatos de DEGEM:zonas_seguras en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_seguras/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "zonas_seguras"
    alt_label:
      - "DEGEM:zonas_seguras"
      - "geodatosbolivia_lapaz_ssem_degem_zonas_seguras"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_zonas_seguras/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5869
      sha256: "36978dbc9b132f96406d10d7caab4c9a4dacc4c8ba7560910db5791039a7a56e"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_zonas_seguras/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10186
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_zonas_seguras/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19281
      sha256: "e42217fee723318b6b583445e0e34e797d8d777e69466a644f017a526de7f4c8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_seguras/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_seguras/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_seguras/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.152412, -16.547243, -68.068332, -16.474518]
---

# zonas_seguras

Capa vectorial DEGEM:zonas_seguras de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `DEGEM:zonas_seguras`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_degem_zonas_seguras`](https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_zonas_seguras)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-68.152412, -16.547243, -68.068332, -16.474518]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_seguras/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_zonas_seguras) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_zonas_seguras`).
[^metadata]: Metadatos de DEGEM:zonas_seguras en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_seguras/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_seguras/datapackage.json`).
