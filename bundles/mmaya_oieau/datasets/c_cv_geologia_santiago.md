---
type: "Dataset"
title: "CV_ENV_geologia_santiago"
description: "Capa vectorial c_cv:geologia_santiago de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_geologia_santiago"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_geologia_santiago)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_geologia_santiago/metadata.json"
    title: "Metadatos de c_cv:geologia_santiago en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_geologia_santiago/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_ENV_geologia_santiago"
    alt_label:
      - "c_cv:geologia_santiago"
      - "geodatosbolivia_mmaya_oieau_c_cv_geologia_santiago"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_geologia_santiago/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1791760
      sha256: "1b8c4fb9de441193a6337fa60625ea6c79fe1f13509d56712242e9a54ea9b9a6"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_geologia_santiago/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4607786
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_geologia_santiago/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 557750
      sha256: "329208b4911dd59d2b8e1b27373b988877f00b09efd68237dc2d890e2552e2ec"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_geologia_santiago/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_geologia_santiago/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_geologia_santiago/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-23.781586, 14.899809, -23.428397, 15.340318]
---

# CV_ENV_geologia_santiago

Capa vectorial c_cv:geologia_santiago de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:geologia_santiago`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_geologia_santiago`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_geologia_santiago)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 976
- **Extensión WGS84:** `[-23.781586, 14.899809, -23.428397, 15.340318]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_geologia_santiago/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_geologia_santiago) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_geologia_santiago`).
[^metadata]: Metadatos de c_cv:geologia_santiago en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_geologia_santiago/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_geologia_santiago/datapackage.json`).
