---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Índice de Aridez"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe el índice de aridez que existe en la cuenca del rio pampa Huari, elaborado en base a datos disponibles en SENAMHI 2017 y aplicación de la clasificación del IDEAM. Índice: - Altamente deficitario de agua - Deficitario de agua moderado y de…"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_indice_aridez"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_indice_aridez)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_indice_aridez/metadata.json"
    title: "Metadatos de geonode:indice_aridez en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_indice_aridez/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Índice de Aridez"
    alt_label:
      - "geonode:indice_aridez"
      - "geodatosbolivia_mmaya_siarh_2_geonode_indice_aridez"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_indice_aridez/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27486
      sha256: "54a13778e448a2bd734d0b8f480e0f557249fae8a086303fabce7e571674c6d4"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_indice_aridez/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 70761
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_indice_aridez/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 64118
      sha256: "cb755cef5e1531b93b171d82b43631eb269129a201ff1cadea4026f1ff08e115"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_indice_aridez/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_indice_aridez/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_indice_aridez/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.187604, -19.734643, -65.638864, -19.294209]
---

# Plan Director Cuenca Río Pampa Huari – Índice de Aridez

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe el índice de aridez que existe en la cuenca del rio pampa Huari, elaborado en base a datos disponibles en SENAMHI 2017 y aplicación de la clasificación del IDEAM.

Índice:
-	Altamente deficitario de agua
-	Deficitario de agua moderado y deficitario de agua 
-	 Moderado

## Ficha técnica

- **Capa original:** `geonode:indice_aridez`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_indice_aridez`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_indice_aridez)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 24
- **Extensión WGS84:** `[-66.187604, -19.734643, -65.638864, -19.294209]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_indice_aridez/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_indice_aridez) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_indice_aridez`).
[^metadata]: Metadatos de geonode:indice_aridez en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_indice_aridez/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_indice_aridez/datapackage.json`).
