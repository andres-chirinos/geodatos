---
type: "Dataset"
title: "CV_ENV_alta_infiltracao"
description: "Capa vectorial c_cv:alta_infiltracao de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_alta_infiltracao"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_alta_infiltracao)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_alta_infiltracao/metadata.json"
    title: "Metadatos de c_cv:alta_infiltracao en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_alta_infiltracao/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_ENV_alta_infiltracao"
    alt_label:
      - "c_cv:alta_infiltracao"
      - "geodatosbolivia_mmaya_oieau_c_cv_alta_infiltracao"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_alta_infiltracao/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19459
      sha256: "66114a117aea2f829032796355e50d413e9f12b6812f03949107132afb432354"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_alta_infiltracao/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 41727
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_alta_infiltracao/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20592
      sha256: "0688a3207755d736b307b9577249536e7bc5171b16c41ea4021cd2fc99b7065c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_alta_infiltracao/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_alta_infiltracao/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_alta_infiltracao/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-24.9159, 16.850077, -24.862149, 16.866503]
---

# CV_ENV_alta_infiltracao

Capa vectorial c_cv:alta_infiltracao de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:alta_infiltracao`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_alta_infiltracao`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_alta_infiltracao)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-24.9159, 16.850077, -24.862149, 16.866503]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_alta_infiltracao/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_alta_infiltracao) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_alta_infiltracao`).
[^metadata]: Metadatos de c_cv:alta_infiltracao en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_alta_infiltracao/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_alta_infiltracao/datapackage.json`).
