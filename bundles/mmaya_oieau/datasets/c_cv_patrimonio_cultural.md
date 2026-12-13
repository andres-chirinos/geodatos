---
type: "Dataset"
title: "CV_ENV_patrimonio_cultural"
description: "Capa vectorial c_cv:patrimonio_cultural de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_patrimonio_cultural"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_patrimonio_cultural)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_patrimonio_cultural/metadata.json"
    title: "Metadatos de c_cv:patrimonio_cultural en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_patrimonio_cultural/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_ENV_patrimonio_cultural"
    alt_label:
      - "c_cv:patrimonio_cultural"
      - "geodatosbolivia_mmaya_oieau_c_cv_patrimonio_cultural"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_patrimonio_cultural/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5776
      sha256: "c95ec9eefdf7eabc653284c54e19a21f22e702a431bbc330a0c0962571683512"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_patrimonio_cultural/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5722
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_patrimonio_cultural/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17960
      sha256: "f58d9ef4a7dddebe38bbf11e793e5f0b384ca226f6e231bb0422d0c81b3a3ee0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_patrimonio_cultural/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_patrimonio_cultural/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_patrimonio_cultural/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-24.929015, 16.888663, -24.913565, 16.896198]
---

# CV_ENV_patrimonio_cultural

Capa vectorial c_cv:patrimonio_cultural de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:patrimonio_cultural`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_patrimonio_cultural`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_patrimonio_cultural)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-24.929015, 16.888663, -24.913565, 16.896198]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_patrimonio_cultural/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_patrimonio_cultural) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_patrimonio_cultural`).
[^metadata]: Metadatos de c_cv:patrimonio_cultural en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_patrimonio_cultural/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_patrimonio_cultural/datapackage.json`).
