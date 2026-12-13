---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir – Isoyetas"
description: "PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la distribución espacial de Isoyetas del Plan Director de la Cuenca del Río Guadalquivir."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_isoyectas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_isoyectas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyectas/metadata.json"
    title: "Metadatos de geonode:isoyectas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyectas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir – Isoyetas"
    alt_label:
      - "geonode:isoyectas"
      - "geodatosbolivia_mmaya_siarh_2_geonode_isoyectas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_isoyectas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 115801
      sha256: "28d5c44bb70602df29e76173aff9cacca1325fe4c4a3c2a5a08e8056e03dd92b"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_isoyectas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 296430
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_isoyectas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 67628
      sha256: "d13ed76aaec9caccabf7c4fcd431d30ee4c49f313d3dcc2d9a225857a4f78790"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyectas/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyectas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyectas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.037292, -22.059998, -64.410327, -21.215684]
---

# Plan Director Cuenca Río Guadalquivir – Isoyetas

PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la distribución espacial de Isoyetas del Plan Director de la Cuenca del Río Guadalquivir.

## Ficha técnica

- **Capa original:** `geonode:isoyectas`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_isoyectas`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_isoyectas)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 33
- **Extensión WGS84:** `[-65.037292, -22.059998, -64.410327, -21.215684]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyectas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_isoyectas) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_isoyectas`).
[^metadata]: Metadatos de geonode:isoyectas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyectas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyectas/datapackage.json`).
