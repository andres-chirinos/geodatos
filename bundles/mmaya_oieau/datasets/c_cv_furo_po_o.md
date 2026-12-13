---
type: "Dataset"
title: "CV_UP_furo_poço"
description: "Capa vectorial c_cv:furo_poço de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_furo_po_o"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_furo_po_o)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_furo_po_o/metadata.json"
    title: "Metadatos de c_cv:furo_poço en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_furo_po_o/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_UP_furo_poço"
    alt_label:
      - "c_cv:furo_poço"
      - "geodatosbolivia_mmaya_oieau_c_cv_furo_po_o"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_furo_po_o/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 66773
      sha256: "c0123774e50cd452b95f655b9d9a8619af7189ca1b5ec7fa4ec08ec14bb665de"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_furo_po_o/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 979925
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_furo_po_o/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38388
      sha256: "c6b219e28c7401c3c52e9d9fca251ba90b9ef20e95bd2fad389e602210794f61"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_furo_po_o/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_furo_po_o/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_furo_po_o/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-23.852, 14.9029, -23.3154, 16.049119]
---

# CV_UP_furo_poço

Capa vectorial c_cv:furo_poço de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:furo_poço`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_furo_po_o`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_furo_po_o)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1089
- **Extensión WGS84:** `[-23.852, 14.9029, -23.3154, 16.049119]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_furo_po_o/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_furo_po_o) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_furo_po_o`).
[^metadata]: Metadatos de c_cv:furo_poço en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_furo_po_o/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_furo_po_o/datapackage.json`).
