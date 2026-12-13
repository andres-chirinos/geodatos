---
type: "Dataset"
title: "smipsumideros"
description: "Capa vectorial peaton:smipsumideros de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_peaton_smipsumideros"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_peaton_smipsumideros)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_smipsumideros/metadata.json"
    title: "Metadatos de peaton:smipsumideros en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_smipsumideros/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "smipsumideros"
    alt_label:
      - "peaton:smipsumideros"
      - "geodatosbolivia_lapaz_ssem_peaton_smipsumideros"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_peaton_smipsumideros/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3378
      sha256: "1fb34c53970c6821ee8da7c2b3c180663d39934a46bf907a10d5fffa02dfb62a"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_peaton_smipsumideros/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3558
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_peaton_smipsumideros/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17239
      sha256: "fe994c48b4b0eccee4117340cde05085263a19f1717c6b3e135853c77706d4e8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_smipsumideros/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_smipsumideros/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_smipsumideros/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.115341, -16.502307, -68.105069, -16.493516]
---

# smipsumideros

Capa vectorial peaton:smipsumideros de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `peaton:smipsumideros`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_peaton_smipsumideros`](https://archive.org/details/geodatosbolivia_lapaz_ssem_peaton_smipsumideros)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-68.115341, -16.502307, -68.105069, -16.493516]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_smipsumideros/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_peaton_smipsumideros) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_peaton_smipsumideros`).
[^metadata]: Metadatos de peaton:smipsumideros en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_smipsumideros/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_smipsumideros/datapackage.json`).
