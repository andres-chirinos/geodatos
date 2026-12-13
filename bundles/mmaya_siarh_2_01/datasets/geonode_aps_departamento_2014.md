---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir - Área Protegida Departamental"
description: "PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la georreferenciación e información del area protegida departamental del Plan Director de la Cuenca del Río Guadalquivir."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aps_departamento_2014"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_aps_departamento_2014)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aps_departamento_2014/metadata.json"
    title: "Metadatos de geonode:aps_departamento_2014 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aps_departamento_2014/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir - Área Protegida Departamental"
    alt_label:
      - "geonode:aps_departamento_2014"
      - "geodatosbolivia_mmaya_siarh_2_geonode_aps_departamento_2014"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aps_departamento_2014/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3458
      sha256: "6bf5bed815aaae9ed6fea9ecb48526115b601494f539978b2d9afb55f0cd480b"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aps_departamento_2014/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 766
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aps_departamento_2014/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16999
      sha256: "4cc057f57683524402b6aba55be1ab09648b6107aa44fcf65ae9abc2e667a2d3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aps_departamento_2014/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aps_departamento_2014/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aps_departamento_2014/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.74922, -21.503062, -64.731935, -21.484052]
---

# Plan Director Cuenca Río Guadalquivir - Área Protegida Departamental

PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la georreferenciación e información del area protegida departamental del Plan Director de la Cuenca del Río Guadalquivir.

## Ficha técnica

- **Capa original:** `geonode:aps_departamento_2014`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_aps_departamento_2014`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aps_departamento_2014)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.74922, -21.503062, -64.731935, -21.484052]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aps_departamento_2014/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_aps_departamento_2014) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aps_departamento_2014`).
[^metadata]: Metadatos de geonode:aps_departamento_2014 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aps_departamento_2014/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aps_departamento_2014/datapackage.json`).
