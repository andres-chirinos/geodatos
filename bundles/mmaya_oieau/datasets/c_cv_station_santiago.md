---
type: "Dataset"
title: "CV_MO_estacao_santiago"
description: "Capa vectorial c_cv:Station_Santiago de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_station_santiago"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_station_santiago)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_station_santiago/metadata.json"
    title: "Metadatos de c_cv:Station_Santiago en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_station_santiago/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_MO_estacao_santiago"
    alt_label:
      - "c_cv:Station_Santiago"
      - "geodatosbolivia_mmaya_oieau_c_cv_station_santiago"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_station_santiago/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13793
      sha256: "b929464d916180b505e226dc02801b6fc256c9f224b71bda4f38769b413808ff"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_station_santiago/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 55176
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_station_santiago/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22979
      sha256: "61f442549fe73020a076069e81dce6f94d6f84a39745b387161955a016682819"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_station_santiago/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_station_santiago/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_station_santiago/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-24.705456, 14.55477, -20.0292, 16.93906]
---

# CV_MO_estacao_santiago

Capa vectorial c_cv:Station_Santiago de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:Station_Santiago`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_station_santiago`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_station_santiago)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 162
- **Extensión WGS84:** `[-24.705456, 14.55477, -20.0292, 16.93906]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_station_santiago/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_station_santiago) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_station_santiago`).
[^metadata]: Metadatos de c_cv:Station_Santiago en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_station_santiago/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_station_santiago/datapackage.json`).
