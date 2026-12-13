---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir - Ductos"
description: "PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la distribución espacial de ductos en el marco del Plan Director de la Cuenca del Río Guadalquivir."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ductos_ypfb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_ductos_ypfb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ductos_ypfb/metadata.json"
    title: "Metadatos de geonode:ductos_ypfb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ductos_ypfb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir - Ductos"
    alt_label:
      - "geonode:ductos_ypfb"
      - "geodatosbolivia_mmaya_siarh_2_geonode_ductos_ypfb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ductos_ypfb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 54551
      sha256: "83d65a2460299a8d05f7fcad3236dd9a53279908f0603cda78cce459edf7c581"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ductos_ypfb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 129557
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ductos_ypfb/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 39337
      sha256: "65eeef34d68cac586a1d41bac603a8930eadc041003c7f7ddff19e94745bbeec"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ductos_ypfb/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ductos_ypfb/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ductos_ypfb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.92247, -21.56692, -64.402901, -21.378097]
---

# Plan Director Cuenca Río Guadalquivir - Ductos

PDCRGu (Plan Director de la Cuenca Río Guadalquivir).  Muestra la distribución espacial de ductos en el marco del Plan Director de la Cuenca del Río Guadalquivir.

## Ficha técnica

- **Capa original:** `geonode:ductos_ypfb`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_ductos_ypfb`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ductos_ypfb)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-64.92247, -21.56692, -64.402901, -21.378097]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ductos_ypfb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_ductos_ypfb) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ductos_ypfb`).
[^metadata]: Metadatos de geonode:ductos_ypfb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ductos_ypfb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ductos_ypfb/datapackage.json`).
