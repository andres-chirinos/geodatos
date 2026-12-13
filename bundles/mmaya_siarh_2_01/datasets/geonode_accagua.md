---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita – Acceso a Agua Potable"
description: "PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la información relevante de Acceso a agua potable en el marco del Plan Director de la Cuenca del Río Cotagaita."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_accagua"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_accagua)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_accagua/metadata.json"
    title: "Metadatos de geonode:accagua en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_accagua/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita – Acceso a Agua Potable"
    alt_label:
      - "geonode:accagua"
      - "geodatosbolivia_mmaya_siarh_2_geonode_accagua"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_accagua/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 151386
      sha256: "766a8d74a28c08b608e9ed2c4872d2e1690a7cf43222f673ae30bb6485bebbdf"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_accagua/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 395631
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_accagua/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 88706
      sha256: "77af8effa77fef1df3a90d237e158f98a055161e23cbb0fe9e8a2778e3ab9985"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_accagua/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_accagua/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_accagua/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.369667, -21.375014, -65.416008, -20.295408]
---

# Plan Director Cuenca Río Cotagaita – Acceso a Agua Potable

PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la información relevante de Acceso a agua potable en el marco del Plan Director de la Cuenca del Río Cotagaita.

## Ficha técnica

- **Capa original:** `geonode:accagua`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_accagua`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_accagua)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-66.369667, -21.375014, -65.416008, -20.295408]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_accagua/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_accagua) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_accagua`).
[^metadata]: Metadatos de geonode:accagua en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_accagua/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_accagua/datapackage.json`).
