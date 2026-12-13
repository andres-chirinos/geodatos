---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacaní – Zona de Recarga Acuífera"
description: "PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la ubicación y la información relevante de zonas de recarga acuífera, en el marco del Plan Director de la Cuenca del Río Yapacaní."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_recarga_acuifera"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_recarga_acuifera)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_recarga_acuifera/metadata.json"
    title: "Metadatos de geonode:recarga_acuifera en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_recarga_acuifera/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacaní – Zona de Recarga Acuífera"
    alt_label:
      - "geonode:recarga_acuifera"
      - "geodatosbolivia_mmaya_siarh_2_geonode_recarga_acuifera"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_recarga_acuifera/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5300059
      sha256: "6d466a325c5227235add5779baad3c3c0465972bf1cfb3f04a569a90e326c100"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_recarga_acuifera/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11367634
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_recarga_acuifera/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1886297
      sha256: "2e39c07f02ed13e4f7074cac9e671d6bdcbc8675ad7920b32f8b8faefd291a99"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_recarga_acuifera/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_recarga_acuifera/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_recarga_acuifera/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.48698, -18.553952, -63.466531, -15.972913]
---

# Plan Director Cuenca Río Yapacaní – Zona de Recarga Acuífera

PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la ubicación y la información relevante de zonas de recarga acuífera, en el marco del Plan Director de la Cuenca del Río Yapacaní.

## Ficha técnica

- **Capa original:** `geonode:recarga_acuifera`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_recarga_acuifera`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_recarga_acuifera)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-64.48698, -18.553952, -63.466531, -15.972913]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_recarga_acuifera/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_recarga_acuifera) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_recarga_acuifera`).
[^metadata]: Metadatos de geonode:recarga_acuifera en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_recarga_acuifera/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_recarga_acuifera/datapackage.json`).
