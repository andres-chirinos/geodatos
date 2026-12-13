---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir - Área Urbana Tomatitas"
description: "PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la georreferenciación e información del area urbana Tomatitas, del Plan Director de la Cuenca del Río Guadalquivir."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_area_urb_tomatitas_homologado"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_area_urb_tomatitas_homologado)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_urb_tomatitas_homologado/metadata.json"
    title: "Metadatos de geonode:area_urb_tomatitas_homologado en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_urb_tomatitas_homologado/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir - Área Urbana Tomatitas"
    alt_label:
      - "geonode:area_urb_tomatitas_homologado"
      - "geodatosbolivia_mmaya_siarh_2_geonode_area_urb_tomatitas_homologado"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_area_urb_tomatitas_homologado/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4229
      sha256: "455c1f5bd9dd79051a26114c0349a21753511e9ee56e5d233e3e1d18f574e2b5"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_area_urb_tomatitas_homologado/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4496
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_area_urb_tomatitas_homologado/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18515
      sha256: "e442bc73ee63248f37522a099a662f6575330c2adf64bb39f3655af911509c70"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_urb_tomatitas_homologado/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_urb_tomatitas_homologado/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_urb_tomatitas_homologado/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.794047, -21.511786, -64.756661, -21.475512]
---

# Plan Director Cuenca Río Guadalquivir - Área Urbana Tomatitas

PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la georreferenciación e información del area urbana Tomatitas, del Plan Director de la Cuenca del Río Guadalquivir.

## Ficha técnica

- **Capa original:** `geonode:area_urb_tomatitas_homologado`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_area_urb_tomatitas_homologado`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_area_urb_tomatitas_homologado)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.794047, -21.511786, -64.756661, -21.475512]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_urb_tomatitas_homologado/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_area_urb_tomatitas_homologado) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_area_urb_tomatitas_homologado`).
[^metadata]: Metadatos de geonode:area_urb_tomatitas_homologado en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_urb_tomatitas_homologado/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_urb_tomatitas_homologado/datapackage.json`).
