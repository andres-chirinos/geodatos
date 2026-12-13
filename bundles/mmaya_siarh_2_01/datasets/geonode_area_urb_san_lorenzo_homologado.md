---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir -Área Urbana San Lorenzo"
description: "PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la georreferenciación e información del area urbabana San Lorenzo, del Plan Director de la Cuenca del Río Guadalquivir."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_area_urb_san_lorenzo_homologado"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_area_urb_san_lorenzo_homologado)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_urb_san_lorenzo_homologado/metadata.json"
    title: "Metadatos de geonode:area_urb_san_lorenzo_homologado en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_urb_san_lorenzo_homologado/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir -Área Urbana San Lorenzo"
    alt_label:
      - "geonode:area_urb_san_lorenzo_homologado"
      - "geodatosbolivia_mmaya_siarh_2_geonode_area_urb_san_lorenzo_homologado"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_area_urb_san_lorenzo_homologado/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3062
      sha256: "de6c73aa66a8c6a4371db351ce8266c2c961dee53deff884835a4f18a9821fde"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_area_urb_san_lorenzo_homologado/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1494
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_area_urb_san_lorenzo_homologado/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17340
      sha256: "029f1c20bb112727b1e8c2ef8a09dd9ed8eb8436e72f3faa20667685f70edfe1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_urb_san_lorenzo_homologado/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_urb_san_lorenzo_homologado/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_urb_san_lorenzo_homologado/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.759289, -21.425564, -64.742121, -21.41077]
---

# Plan Director Cuenca Río Guadalquivir -Área Urbana San Lorenzo

PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la georreferenciación e información del area urbabana San Lorenzo, del Plan Director de la Cuenca del Río Guadalquivir.

## Ficha técnica

- **Capa original:** `geonode:area_urb_san_lorenzo_homologado`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_area_urb_san_lorenzo_homologado`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_area_urb_san_lorenzo_homologado)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.759289, -21.425564, -64.742121, -21.41077]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_urb_san_lorenzo_homologado/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_area_urb_san_lorenzo_homologado) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_area_urb_san_lorenzo_homologado`).
[^metadata]: Metadatos de geonode:area_urb_san_lorenzo_homologado en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_urb_san_lorenzo_homologado/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_urb_san_lorenzo_homologado/datapackage.json`).
