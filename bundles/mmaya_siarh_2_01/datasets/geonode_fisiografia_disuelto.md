---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Fisiografía"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Hua Describe las unidades fisiográficas en la cuenca como planicies, llanuras, colinas altas, serranías medias, montañas bajas, montañas medias, montañas altas."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_disuelto"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_disuelto)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fisiografia_disuelto/metadata.json"
    title: "Metadatos de geonode:fisiografia_disuelto en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fisiografia_disuelto/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Fisiografía"
    alt_label:
      - "geonode:fisiografia_disuelto"
      - "geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_disuelto"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_disuelto/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2233040
      sha256: "55b5bcead3a4e53d8d47ed106e48f65ac69d3590224e73346385553f70ea4da4"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_disuelto/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6659225
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_disuelto/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 469427
      sha256: "30ae4dec2bfa551ae7365a86c3ea55bac178e6ecb0919370d22b7ade9e4aa32c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fisiografia_disuelto/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fisiografia_disuelto/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fisiografia_disuelto/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.187786, -19.73484, -65.639049, -19.294293]
---

# Plan Director Cuenca Río Pampa Huari – Fisiografía

PDCRPH (Plan Director de la Cuenca Rio Pampa Hua Describe las unidades fisiográficas en la cuenca como planicies, llanuras, colinas altas, serranías medias, montañas bajas, montañas medias, montañas altas.

## Ficha técnica

- **Capa original:** `geonode:fisiografia_disuelto`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_disuelto`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_disuelto)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-66.187786, -19.73484, -65.639049, -19.294293]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fisiografia_disuelto/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_disuelto) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_fisiografia_disuelto`).
[^metadata]: Metadatos de geonode:fisiografia_disuelto en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fisiografia_disuelto/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fisiografia_disuelto/datapackage.json`).
