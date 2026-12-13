---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Fisiografía"
description: "Capa vectorial geonode:fisiografia_3 de Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fisiografia_3/metadata.json"
    title: "Metadatos de geonode:fisiografia_3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fisiografia_3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Fisiografía"
    alt_label:
      - "geonode:fisiografia_3"
      - "geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 166577
      sha256: "1579f251d2ead72d4f8cce4f31678de7e02233adf5871b2f6420114a0ad4722d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 644210
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 173786
      sha256: "4240115142c9b4594000a247f5342e3fc03398d6404d2c69fbb7903e38cc1f4a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fisiografia_3/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fisiografia_3/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fisiografia_3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.790902, -18.733975, -64.111902, -17.490575]
---

# Plan Director Cuenca Río Mizque - Fisiografía

Capa vectorial geonode:fisiografia_3 de Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:fisiografia_3`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_3`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_3)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 353
- **Extensión WGS84:** `[-65.790902, -18.733975, -64.111902, -17.490575]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fisiografia_3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_3) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_3`).
[^metadata]: Metadatos de geonode:fisiografia_3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fisiografia_3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fisiografia_3/datapackage.json`).
