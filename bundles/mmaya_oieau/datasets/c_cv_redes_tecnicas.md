---
type: "Dataset"
title: "CV_ENV_redes_tecnicas"
description: "Capa vectorial c_cv:redes_tecnicas de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_redes_tecnicas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_redes_tecnicas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_redes_tecnicas/metadata.json"
    title: "Metadatos de c_cv:redes_tecnicas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_redes_tecnicas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_ENV_redes_tecnicas"
    alt_label:
      - "c_cv:redes_tecnicas"
      - "geodatosbolivia_mmaya_oieau_c_cv_redes_tecnicas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_redes_tecnicas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2680
      sha256: "716edde919564c32391299cf42772d08e64763d4fb968fae312f695d3eaf0be7"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_redes_tecnicas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 922
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_redes_tecnicas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16833
      sha256: "050030787aac81c1da93e9e504e7cf922c5fe73a59053b8b645e21ffd33e824c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_redes_tecnicas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_redes_tecnicas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_redes_tecnicas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-24.908069, 16.856905, -24.86417, 16.900963]
---

# CV_ENV_redes_tecnicas

Capa vectorial c_cv:redes_tecnicas de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:redes_tecnicas`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_redes_tecnicas`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_redes_tecnicas)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-24.908069, 16.856905, -24.86417, 16.900963]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_redes_tecnicas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_redes_tecnicas) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_redes_tecnicas`).
[^metadata]: Metadatos de c_cv:redes_tecnicas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_redes_tecnicas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_redes_tecnicas/datapackage.json`).
