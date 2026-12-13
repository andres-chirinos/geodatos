---
type: "Dataset"
title: "Unidades Hidrograficas - Nivel 4"
description: "Limite de unidades hidrográficas nivel 4 con codificación pfafstetter"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uh_nivel4/metadata.json"
    title: "Metadatos de geonode:uh_nivel4_ en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uh_nivel4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades Hidrograficas - Nivel 4"
    alt_label:
      - "geonode:uh_nivel4_"
      - "geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 29637860
      sha256: "735592aec73a5baf52f5d86e9a013caa60d4af890e5ebe4f3374e1f9b4f82375"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 95247034
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4920963
      sha256: "a456b511811ee07371167132e5285d1865b8bd4bf71b3c21b032b03ddb035405"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uh_nivel4/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uh_nivel4/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uh_nivel4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# Unidades Hidrograficas - Nivel 4

Limite de unidades hidrográficas nivel 4 con codificación pfafstetter

## Ficha técnica

- **Capa original:** `geonode:uh_nivel4_`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel4`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel4)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 338
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uh_nivel4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel4) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel4`).
[^metadata]: Metadatos de geonode:uh_nivel4_ en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uh_nivel4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uh_nivel4/datapackage.json`).
