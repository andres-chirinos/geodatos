---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Botaderos de Residuos Sólidos"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicación y la información relevante de los botaderos de residuos sólidos, en el marco del Plan Director de la Cuenca del Lago Poopó."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_rd_rsd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_rd_rsd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_rd_rsd/metadata.json"
    title: "Metadatos de geonode:rd_rsd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_rd_rsd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Botaderos de Residuos Sólidos"
    alt_label:
      - "geonode:rd_rsd"
      - "geodatosbolivia_mmaya_siarh_2_geonode_rd_rsd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_rd_rsd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4583
      sha256: "155e81f23692c37192bd6a97d5a1821f66e48d9c5440c181672b337e06453fc6"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_rd_rsd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6917
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_rd_rsd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25628
      sha256: "a52234b3a286f0070036956e5c56a49df128e8cc73265076c2de265852369bf6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_rd_rsd/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_rd_rsd/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_rd_rsd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.919291, -19.189231, -66.761721, -17.594714]
---

# Plan Director Cuenca Lago Poopó - Botaderos de Residuos Sólidos

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicación y la información relevante de los botaderos de residuos sólidos, en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:rd_rsd`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_rd_rsd`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_rd_rsd)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-67.919291, -19.189231, -66.761721, -17.594714]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_rd_rsd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_rd_rsd) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_rd_rsd`).
[^metadata]: Metadatos de geonode:rd_rsd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_rd_rsd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_rd_rsd/datapackage.json`).
