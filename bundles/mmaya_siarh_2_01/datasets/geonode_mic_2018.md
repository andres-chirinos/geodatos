---
type: "Dataset"
title: "Proyectos MIC 2018 (PNC II)"
description: "Proyectos de Manejo Integral de Cuencas (MIC) para la gestión 2018, en el marco del Plan Nacional de Cuencas (PNC)"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mic_2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mic_2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mic_2018/metadata.json"
    title: "Metadatos de geonode:mic_2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mic_2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos MIC 2018 (PNC II)"
    alt_label:
      - "geonode:mic_2018"
      - "geodatosbolivia_mmaya_siarh_2_geonode_mic_2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mic_2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 459330
      sha256: "f768218bc00a433b23dfd3ebf3d8d97e55c939197aa0db8ff718457005fed977"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mic_2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 919960
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mic_2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 51483
      sha256: "cc68720fa8ca70e521d2b2e68b858165fafd402d8eee8720ddbd493645d44625"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mic_2018/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mic_2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mic_2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.929386, -20.882933, -63.418764, -15.772432]
---

# Proyectos MIC 2018 (PNC II)

Proyectos de Manejo Integral de Cuencas (MIC) para la gestión 2018, en el marco del Plan Nacional de Cuencas (PNC)

## Ficha técnica

- **Capa original:** `geonode:mic_2018`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_mic_2018`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mic_2018)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 21
- **Extensión WGS84:** `[-68.929386, -20.882933, -63.418764, -15.772432]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mic_2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mic_2018) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mic_2018`).
[^metadata]: Metadatos de geonode:mic_2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mic_2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mic_2018/datapackage.json`).
