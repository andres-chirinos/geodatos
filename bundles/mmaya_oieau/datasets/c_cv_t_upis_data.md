---
type: "Dataset"
title: "CV_UP_Furo discharge data (m3/s)"
description: "Capa vectorial c_cv:t_upis_data de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_t_upis_data"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_t_upis_data)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_t_upis_data/metadata.json"
    title: "Metadatos de c_cv:t_upis_data en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_t_upis_data/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_UP_Furo discharge data (m3/s)"
    alt_label:
      - "c_cv:t_upis_data"
      - "geodatosbolivia_mmaya_oieau_c_cv_t_upis_data"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_t_upis_data/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3484
      sha256: "2301fbf50b261898cda3cf13379f4e15124e631ff07c472bfb01fc094093938f"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_t_upis_data/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4614
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_t_upis_data/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17894
      sha256: "5ef48eb151231e37cc08747b8b34caf69e776bf7c1e5c41b8ba3dd3055fb8c3d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_t_upis_data/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_t_upis_data/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_t_upis_data/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-23.61753, 15.049828, -23.547361, 15.072712]
---

# CV_UP_Furo discharge data (m3/s)

Capa vectorial c_cv:t_upis_data de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:t_upis_data`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_t_upis_data`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_t_upis_data)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-23.61753, 15.049828, -23.547361, 15.072712]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_t_upis_data/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_t_upis_data) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_t_upis_data`).
[^metadata]: Metadatos de c_cv:t_upis_data en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_t_upis_data/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_t_upis_data/datapackage.json`).
