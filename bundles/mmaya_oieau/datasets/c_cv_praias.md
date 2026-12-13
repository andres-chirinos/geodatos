---
type: "Dataset"
title: "CV_ENV_praias"
description: "Capa vectorial c_cv:praias de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_oieau"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_praias"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_praias)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_praias/metadata.json"
    title: "Metadatos de c_cv:praias en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_ENV_praias"
    alt_label:
      - "c_cv:praias"
      - "geodatosbolivia_mmaya_oieau_c_cv_praias"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_praias/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16700
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_praias/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 39473
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_oieau.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# CV_ENV_praias

Capa vectorial c_cv:praias de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:praias`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_praias`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_praias)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 130

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_praias) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_praias`).
[^metadata]: Metadatos de c_cv:praias en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_praias/metadata.json`).
