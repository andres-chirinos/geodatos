---
type: "Dataset"
title: "Plan Director Cuenca Río Tupiza – Establecimientos de Salud"
description: "PDCRT (Plan Director de la Cuenca Río Tupiza). Muestra la ubicación y la información relevante de los establecimientos de salud en el marco del Plan Director de la Cuenca del Río Tupiza."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_establecim_salud"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_establecim_salud)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecim_salud/metadata.json"
    title: "Metadatos de geonode:establecim_salud en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecim_salud/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Tupiza – Establecimientos de Salud"
    alt_label:
      - "geonode:establecim_salud"
      - "geodatosbolivia_mmaya_siarh_2_geonode_establecim_salud"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_establecim_salud/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3752
      sha256: "a3e649d7a4c2002895ec2d13a73710c3886f1a54763aecb23fd8a56668e1c4ad"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_establecim_salud/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4526
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_establecim_salud/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18536
      sha256: "42488d05a1c6ededf4471b69be7b9011f046e57afca99b45134472b4de16ab09"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecim_salud/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecim_salud/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecim_salud/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.144, -21.444459, -65.711805, -21.165]
---

# Plan Director Cuenca Río Tupiza – Establecimientos de Salud

PDCRT (Plan Director de la Cuenca Río Tupiza). Muestra la ubicación y la información relevante de  los establecimientos de salud en el marco del Plan Director de la Cuenca del Río Tupiza.

## Ficha técnica

- **Capa original:** `geonode:establecim_salud`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_establecim_salud`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_establecim_salud)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-66.144, -21.444459, -65.711805, -21.165]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecim_salud/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_establecim_salud) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_establecim_salud`).
[^metadata]: Metadatos de geonode:establecim_salud en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecim_salud/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecim_salud/datapackage.json`).
