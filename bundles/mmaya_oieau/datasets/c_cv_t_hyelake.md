---
type: "Dataset"
title: "CV_SW_SWOT Lakes"
description: "Capa vectorial c_cv:t_hyelake de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_t_hyelake"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_t_hyelake)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_t_hyelake/metadata.json"
    title: "Metadatos de c_cv:t_hyelake en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_t_hyelake/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_SW_SWOT Lakes"
    alt_label:
      - "c_cv:t_hyelake"
      - "geodatosbolivia_mmaya_oieau_c_cv_t_hyelake"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_t_hyelake/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4491
      sha256: "b826ce6757a0ad079f74ec47a2e88c030fe10f4ffc8155658efc6f41a9fdccf6"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_t_hyelake/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3654
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_t_hyelake/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17934
      sha256: "ea8583e7417b4b9d25a605978bb880e96f5a747b10f055832d5ace11c0359432"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_t_hyelake/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_t_hyelake/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_t_hyelake/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-25.009669, 15.071221, -22.910279, 16.873901]
---

# CV_SW_SWOT Lakes

Capa vectorial c_cv:t_hyelake de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:t_hyelake`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_t_hyelake`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_t_hyelake)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-25.009669, 15.071221, -22.910279, 16.873901]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_t_hyelake/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_t_hyelake) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_t_hyelake`).
[^metadata]: Metadatos de c_cv:t_hyelake en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_t_hyelake/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_t_hyelake/datapackage.json`).
