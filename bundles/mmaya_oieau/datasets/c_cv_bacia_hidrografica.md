---
type: "Dataset"
title: "CV_SW_bacia_hidrografica"
description: "Capa vectorial c_cv:bacia_hidrografica de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_bacia_hidrografica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_bacia_hidrografica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bacia_hidrografica/metadata.json"
    title: "Metadatos de c_cv:bacia_hidrografica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bacia_hidrografica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_SW_bacia_hidrografica"
    alt_label:
      - "c_cv:bacia_hidrografica"
      - "geodatosbolivia_mmaya_oieau_c_cv_bacia_hidrografica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_bacia_hidrografica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 739755
      sha256: "37a3126c2f4c801d5b267297117ba27e9c0c4d6dd16e1ba846f92060457cc9aa"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_bacia_hidrografica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1779542
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_bacia_hidrografica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 129397
      sha256: "afea0d41fc5bb8f30fbe734dd011eee389f755f95fecc3e1c8708ad28e261459"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bacia_hidrografica/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bacia_hidrografica/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bacia_hidrografica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-25.359987, 14.802536, -22.668085, 17.205119]
---

# CV_SW_bacia_hidrografica

Capa vectorial c_cv:bacia_hidrografica de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:bacia_hidrografica`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_bacia_hidrografica`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_bacia_hidrografica)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 134
- **Extensión WGS84:** `[-25.359987, 14.802536, -22.668085, 17.205119]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bacia_hidrografica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_bacia_hidrografica) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_bacia_hidrografica`).
[^metadata]: Metadatos de c_cv:bacia_hidrografica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bacia_hidrografica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_bacia_hidrografica/datapackage.json`).
