---
type: "Dataset"
title: "smip"
description: "Capa vectorial peaton:smip de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_peaton_smip"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_peaton_smip)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_smip/metadata.json"
    title: "Metadatos de peaton:smip en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_smip/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "smip"
    alt_label:
      - "peaton:smip"
      - "geodatosbolivia_lapaz_ssem_peaton_smip"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_peaton_smip/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2671
      sha256: "4d27cc897512a556512c95dccccdef2d331d176e00ad802b76688c989d4bf839"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_peaton_smip/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2203
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_peaton_smip/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17223
      sha256: "f451038af238caae58094c037441137a7c72019e28021c2640f00457669a2426"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_smip/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_smip/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_smip/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.119073, -16.497233, -68.111332, -16.494789]
---

# smip

Capa vectorial peaton:smip de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `peaton:smip`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_peaton_smip`](https://archive.org/details/geodatosbolivia_lapaz_ssem_peaton_smip)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-68.119073, -16.497233, -68.111332, -16.494789]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_smip/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_peaton_smip) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_peaton_smip`).
[^metadata]: Metadatos de peaton:smip en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_smip/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_smip/datapackage.json`).
