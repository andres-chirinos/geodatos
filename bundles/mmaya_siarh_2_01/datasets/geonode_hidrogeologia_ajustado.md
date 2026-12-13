---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Hidrogeologia"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe las formaciones hidrogeológicas en la cuenca de rio pampa huari como recursos de aguas subterráneas en acuíferos porosos no consolidados, aluviones en causes de rio, etc."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia_ajustado"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia_ajustado)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrogeologia_ajustado/metadata.json"
    title: "Metadatos de geonode:hidrogeologia_ajustado en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrogeologia_ajustado/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Hidrogeologia"
    alt_label:
      - "geonode:hidrogeologia_ajustado"
      - "geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia_ajustado"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia_ajustado/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 105904
      sha256: "32bc2d3d794b1c66a02a18e6a85b2926dfbbfb307f43d9a3d2716fc9e5d12f11"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia_ajustado/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 388328
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia_ajustado/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 155055
      sha256: "90738655f014426c412c7a17fe77f12f6da096aa7f9a28055974b98d31af00e5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrogeologia_ajustado/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrogeologia_ajustado/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrogeologia_ajustado/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.187806, -19.73484, -65.639033, -19.294271]
---

# Plan Director Cuenca Río Pampa Huari – Hidrogeologia

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe las formaciones hidrogeológicas en la cuenca de rio pampa huari como recursos de aguas subterráneas en acuíferos porosos no consolidados, aluviones en causes de rio, etc.

## Ficha técnica

- **Capa original:** `geonode:hidrogeologia_ajustado`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia_ajustado`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia_ajustado)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 70
- **Extensión WGS84:** `[-66.187806, -19.73484, -65.639033, -19.294271]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrogeologia_ajustado/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia_ajustado) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia_ajustado`).
[^metadata]: Metadatos de geonode:hidrogeologia_ajustado en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrogeologia_ajustado/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrogeologia_ajustado/datapackage.json`).
