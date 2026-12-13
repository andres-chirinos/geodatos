---
type: "Dataset"
title: "Plan Director Cuenca Río Tupiza – Proyectos Agua Potable"
description: "PDCRT (Plan Director de la Cuenca Río Tupiza). Muestra la ubicación y la información relevante de Proyectos Agua Potable en el marco del Plan Director de la Cuenca del Río Tupiza."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proy_ap"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_proy_ap)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_ap/metadata.json"
    title: "Metadatos de geonode:proy_ap en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_ap/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Tupiza – Proyectos Agua Potable"
    alt_label:
      - "geonode:proy_ap"
      - "geodatosbolivia_mmaya_siarh_2_geonode_proy_ap"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proy_ap/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4499
      sha256: "c8347d4af6ac5abc56f2a28db626e16cbfcf3706d2a5c36457f21cf7776dff38"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proy_ap/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 759
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proy_ap/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16685
      sha256: "a8531c4b0bf4f235e6e9e15149a3fd5ca3a492502ecf11c2983ee32e554caf1c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_ap/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_ap/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_ap/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.694317, -21.327974, -65.694317, -21.327974]
---

# Plan Director Cuenca Río Tupiza – Proyectos Agua Potable

PDCRT (Plan Director de la Cuenca Río Tupiza). Muestra la ubicación y la información relevante de Proyectos Agua Potable  en el marco del Plan Director de la Cuenca del Río Tupiza.

## Ficha técnica

- **Capa original:** `geonode:proy_ap`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_proy_ap`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proy_ap)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.694317, -21.327974, -65.694317, -21.327974]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_ap/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_proy_ap) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proy_ap`).
[^metadata]: Metadatos de geonode:proy_ap en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_ap/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proy_ap/datapackage.json`).
