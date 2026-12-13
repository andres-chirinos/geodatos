---
type: "Dataset"
title: "Plan Director Cuenca Río Azero – Área Protegida Iñao"
description: "PDCRA (Plan Director de la Cuenca Rio Azero). Muestra Área protegida Iñao, mapa proveniente del Servicio Nacional de Áreas protegidas, del estudio de manejo del Parque IÑAO."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_ap_inao"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_ap_inao)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_ap_inao/metadata.json"
    title: "Metadatos de geonode:azero_ap_inao en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_ap_inao/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Azero – Área Protegida Iñao"
    alt_label:
      - "geonode:azero_ap_inao"
      - "geodatosbolivia_mmaya_siarh_2_geonode_azero_ap_inao"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_ap_inao/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 66322
      sha256: "080f0737a6bf2b1017418669c1c422c23385da81fb778a1d44941273611d4017"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_ap_inao/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 244364
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_ap_inao/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 89662
      sha256: "fdc9a0b473b942a6852c4d51e79488eb578e31a001f8f8c70d407f5b0c91a7b2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_ap_inao/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_ap_inao/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_ap_inao/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.270421, -19.815613, -63.692989, -18.946025]
---

# Plan Director Cuenca Río Azero – Área Protegida Iñao

PDCRA (Plan Director de la Cuenca Rio Azero). Muestra Área protegida Iñao, mapa proveniente del Servicio Nacional de Áreas protegidas, del estudio de manejo del Parque IÑAO.

## Ficha técnica

- **Capa original:** `geonode:azero_ap_inao`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_azero_ap_inao`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_ap_inao)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-64.270421, -19.815613, -63.692989, -18.946025]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_ap_inao/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_ap_inao) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_ap_inao`).
[^metadata]: Metadatos de geonode:azero_ap_inao en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_ap_inao/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_ap_inao/datapackage.json`).
