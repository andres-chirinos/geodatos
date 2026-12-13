---
type: "Dataset"
title: "Plan Director Cuenca Río Cachimayu -Subcuenca Ravelo"
description: "PDCRCa (Plan Director de la Cuenca Rio Cachimayu). Muestra la subcuenca ravelo delimitado y codificado por el metodo Pfafstetterlos, en el marco del Plan Director de la del Río Cachimayu."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cachimayuravelo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cachimayuravelo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayuravelo/metadata.json"
    title: "Metadatos de geonode:cachimayuravelo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayuravelo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cachimayu -Subcuenca Ravelo"
    alt_label:
      - "geonode:cachimayuravelo"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cachimayuravelo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cachimayuravelo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 124894
      sha256: "3b4c706458bc480302d6d35f1163802985fd16c11b8e736c6e1cc4bcf56e3a7d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cachimayuravelo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 356769
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cachimayuravelo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 50970
      sha256: "a2f313b393ab9abb2d9f6379b570509eda28e9837e915c18a3e647f564166e7b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayuravelo/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayuravelo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayuravelo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.861014, -19.313332, -65.16711, -18.701649]
---

# Plan Director Cuenca Río Cachimayu -Subcuenca Ravelo

PDCRCa (Plan Director de la Cuenca Rio Cachimayu). Muestra la subcuenca ravelo delimitado y codificado por el metodo Pfafstetterlos, en el marco del Plan Director de la del Río Cachimayu.

## Ficha técnica

- **Capa original:** `geonode:cachimayuravelo`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cachimayuravelo`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cachimayuravelo)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-65.861014, -19.313332, -65.16711, -18.701649]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayuravelo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cachimayuravelo) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cachimayuravelo`).
[^metadata]: Metadatos de geonode:cachimayuravelo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayuravelo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayuravelo/datapackage.json`).
