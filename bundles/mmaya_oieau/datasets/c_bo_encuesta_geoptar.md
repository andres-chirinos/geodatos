---
type: "Dataset"
title: "BO_UP_Encuesta_GEOPTAR"
description: "Capa vectorial c_bo:Encuesta_GEOPTAR de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_oieau"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_encuesta_geoptar"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_encuesta_geoptar)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_encuesta_geoptar/metadata.json"
    title: "Metadatos de c_bo:Encuesta_GEOPTAR en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_encuesta_geoptar/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BO_UP_Encuesta_GEOPTAR"
    alt_label:
      - "c_bo:Encuesta_GEOPTAR"
      - "geodatosbolivia_mmaya_oieau_c_bo_encuesta_geoptar"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_encuesta_geoptar/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4464
      sha256: "3bf7fbaca797554f1a7f3ac3142a4bcdf3b38ed4cd0cc446cbf3475c3dcc00c7"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_encuesta_geoptar/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8258
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_encuesta_geoptar/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20378
      sha256: "eb1385d12cbdd1ead47cc7ea02adae9192f2d9abdfc32cc20373de3b607d9b77"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_oieau.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_encuesta_geoptar/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_encuesta_geoptar/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_encuesta_geoptar/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.309165, -22.030456, -60.009941, -10.994725]
---

# BO_UP_Encuesta_GEOPTAR

Capa vectorial c_bo:Encuesta_GEOPTAR de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo:Encuesta_GEOPTAR`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_encuesta_geoptar`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_encuesta_geoptar)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 33
- **Extensión WGS84:** `[-68.309165, -22.030456, -60.009941, -10.994725]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_encuesta_geoptar/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_encuesta_geoptar) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_encuesta_geoptar`).
[^metadata]: Metadatos de c_bo:Encuesta_GEOPTAR en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_encuesta_geoptar/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_encuesta_geoptar/datapackage.json`).
