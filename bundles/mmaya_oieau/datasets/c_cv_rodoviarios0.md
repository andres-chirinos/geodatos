---
type: "Dataset"
title: "CV_ENV_rodoviarios0"
description: "Capa vectorial c_cv:rodoviarios0 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_rodoviarios0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_rodoviarios0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_rodoviarios0/metadata.json"
    title: "Metadatos de c_cv:rodoviarios0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_rodoviarios0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_ENV_rodoviarios0"
    alt_label:
      - "c_cv:rodoviarios0"
      - "geodatosbolivia_mmaya_oieau_c_cv_rodoviarios0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_rodoviarios0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6276
      sha256: "1b69296eeb37948580a9ce8cf5f7822ad0d5e77c9fefa5d868e94f4c064987eb"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_rodoviarios0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4083
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_rodoviarios0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17283
      sha256: "40320a3370a448ab154d3def9100fb27fcf8035105e0eb93faf31b2b5a1ab15a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_rodoviarios0/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_rodoviarios0/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_rodoviarios0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-24.876879, 16.852481, -24.870503, 16.858908]
---

# CV_ENV_rodoviarios0

Capa vectorial c_cv:rodoviarios0 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:rodoviarios0`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_rodoviarios0`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_rodoviarios0)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-24.876879, 16.852481, -24.870503, 16.858908]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_rodoviarios0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_rodoviarios0) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_rodoviarios0`).
[^metadata]: Metadatos de c_cv:rodoviarios0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_rodoviarios0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_rodoviarios0/datapackage.json`).
